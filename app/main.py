import asyncio
import hmac
import json
import os
import logging
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, Request, WebSocket, WebSocketDisconnect
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from starlette.middleware.gzip import GZipMiddleware

from . import config
from .auth import AuthError, validate_init_data
from .game.engine import GameError
from .hub import Conn, hub

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
log = logging.getLogger("bunker")

WEBAPP_DIR = Path(__file__).resolve().parent.parent / "webapp"
state = {"bot_username": None, "bot": None}


async def run_bot():
    """Bot orqa fonda: Telegram sekin yoki vaqtincha ochilmasa ham web server ishlab turadi."""
    from aiogram import Bot
    from aiogram.client.default import DefaultBotProperties

    from .bot import create_dispatcher, setup_bot

    from . import payments

    bot = Bot(config.BOT_TOKEN, default=DefaultBotProperties(parse_mode="HTML"))
    state["bot"] = bot
    payments.bot = bot
    try:
        delay = 3
        while True:
            try:
                me = await bot.get_me()
                state["bot_username"] = me.username
                await setup_bot(bot)
                break
            except asyncio.CancelledError:
                raise
            except Exception as e:  # tarmoq xatosi — qayta urinamiz
                log.warning("Telegram'ga ulanib bo'lmadi (%s). %s soniyadan keyin qayta urinaman...", e, delay)
                await asyncio.sleep(delay)
                delay = min(delay * 2, 60)
        log.info("Bot @%s ishga tushdi", state["bot_username"])
        dp = create_dispatcher()
        # pre_checkout_query va to'lov xabarlari ham kelishi uchun
        await dp.start_polling(bot, handle_signals=False, allowed_updates=dp.resolve_used_update_types())
    finally:
        await bot.session.close()


@asynccontextmanager
async def lifespan(app: FastAPI):
    tasks = [asyncio.create_task(hub.cleanup_loop())]
    # Serverga qo'yishdagi eng ko'p uchraydigan xatolar haqida ogohlantirish
    if config.BOT_TOKEN and config.DEV_MODE:
        log.warning("⚠️  DEV_MODE=true! Serverda xavfli: har kim boshqa odam nomidan kira oladi. .env da DEV_MODE=false qiling.")
    if config.BOT_TOKEN and not config.WEBAPP_URL.startswith("https://"):
        log.warning("⚠️  WEBAPP_URL https:// bilan boshlanmaydi — Telegram Mini App'ni ochmaydi.")
    if config.BOT_TOKEN and config.PAYMENTS_ENABLED and not config.ADMIN_IDS:
        log.warning("⚠️  ADMIN_IDS bo'sh — /stats, /refund va murojaatlar ishlamaydi.")
    log.info("Ma'lumotlar bazasi: %s/bunker.db", config.DATA_DIR)
    if config.BOT_TOKEN:
        tasks.append(asyncio.create_task(run_bot()))
    else:
        log.warning("BOT_TOKEN yo'q — faqat web server ishlaydi")
    yield
    for task in tasks:
        task.cancel()
    await asyncio.gather(*tasks, return_exceptions=True)


app = FastAPI(title="Bunker Mini App", lifespan=lifespan)
# JS/CSS/HTML ni siqib yuborish (sekin internetda 3–4 barobar tezroq)
app.add_middleware(GZipMiddleware, minimum_size=800)


class CachedStaticFiles(StaticFiles):
    """index.html — har safar tekshiriladi; versiyali fayllar (?v=), shriftlar va rasmlar — telefonda keshlanadi."""

    async def get_response(self, path, scope):
        resp = await super().get_response(path, scope)
        ctype = resp.headers.get("content-type", "")
        if ctype.startswith("text/html"):
            resp.headers["Cache-Control"] = "no-cache"
        elif b"v=" in scope.get("query_string", b"") or path.startswith(("fonts/", "img/")):
            resp.headers["Cache-Control"] = "public, max-age=31536000, immutable"
        return resp


@app.get("/api/config")
async def api_config():
    return {"bot_username": state["bot_username"], "dev_mode": config.DEV_MODE}


@app.post("/api/admin/url")
async def admin_set_url(request: Request):
    """start.sh tunnel qayta ochilganda chaqiradi: yangi manzil serverni o'chirmasdan qo'llanadi."""
    key = os.getenv("ADMIN_KEY", "")
    data = await request.json()
    if not key or not hmac.compare_digest(str(data.get("key", "")), key):
        return JSONResponse({"ok": False}, status_code=403)
    url = str(data.get("url", "")).strip().rstrip("/")
    if not url.startswith("https://"):
        return JSONResponse({"ok": False, "error": "bad url"}, status_code=400)
    config.WEBAPP_URL = url
    log.info("Mini App manzili yangilandi: %s", url)
    bot = state.get("bot")
    if bot and state.get("bot_username"):
        from .bot import setup_bot
        try:
            await setup_bot(bot)
        except Exception as e:
            log.warning("Menyu tugmasini yangilab bo'lmadi: %s", e)
    return {"ok": True}


_clientlog = {"minute": 0, "n": 0}


@app.post("/api/clientlog")
async def client_log(request: Request):
    """Telefondagi Mini App xatolari shu yerga keladi va terminalda ko'rinadi (daqiqasiga 60 tagacha)."""
    import time as _t
    minute = int(_t.time() // 60)
    if _clientlog["minute"] != minute:
        _clientlog.update(minute=minute, n=0)
    _clientlog["n"] += 1
    if _clientlog["n"] > 60:
        return {"ok": False}
    body = (await request.body())[:600]
    try:
        data = json.loads(body)
        text = f"{data.get('m', '')} (urinish {data.get('a', '?')})"
    except Exception:
        text = body.decode("utf-8", "replace")
    ip = request.headers.get("x-forwarded-for", request.client.host if request.client else "?")
    log.warning("📱 Mini App: %s [%s]", text, ip.split(",")[0])
    return {"ok": True}


@app.get("/health")
async def health():
    return {"ok": True, "rooms": len(hub.rooms), "online": len(hub.conns)}


async def _authenticate(ws: WebSocket) -> dict | None:
    """Birinchi xabar: {"type":"auth","init_data":"..."} (yoki DEV_MODE'da dev_user)."""
    try:
        raw = await asyncio.wait_for(ws.receive_text(), timeout=15)
        msg = json.loads(raw)
    except Exception:
        return None
    if msg.get("type") != "auth":
        return None
    if msg.get("init_data"):
        try:
            return validate_init_data(msg["init_data"], config.BOT_TOKEN)
        except AuthError as e:
            log.info("auth failed: %s", e)
            return None
    if config.DEV_MODE and msg.get("dev_user"):
        uid = int(msg["dev_user"])
        return {"id": uid, "name": str(msg.get("dev_name") or f"Test {uid}"),
                "lang": str(msg.get("lang") or "uz")}
    return None


@app.websocket("/ws")
async def websocket_endpoint(ws: WebSocket):
    await ws.accept()
    user = await _authenticate(ws)
    if not user:
        try:
            await ws.send_json({"type": "error", "code": "auth_failed"})
            await ws.close(code=4001)
        except Exception:
            pass
        return

    conn = Conn(ws, user)
    try:
        await ws.send_json({"type": "hello", "user": {"id": user["id"], "name": user["name"]}})
        await hub.connect(conn)
        while True:
            raw = await ws.receive_text()
            try:
                msg = json.loads(raw)
                await hub.handle(conn, msg)
            except GameError as e:
                await ws.send_json({"type": "error", "code": e.code})
            except (ValueError, TypeError, KeyError):
                await ws.send_json({"type": "error", "code": "bad_request"})
    except WebSocketDisconnect:
        pass
    except Exception:
        log.exception("ws error")
    finally:
        await hub.disconnect(conn)


# Mini App fayllari (index.html, app.js, style.css) — eng oxirida ulanadi
app.mount("/", CachedStaticFiles(directory=WEBAPP_DIR, html=True), name="webapp")
