import asyncio
import json
import logging
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.staticfiles import StaticFiles

from . import config
from .auth import AuthError, validate_init_data
from .game.engine import GameError
from .hub import Conn, hub

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
log = logging.getLogger("bunker")

WEBAPP_DIR = Path(__file__).resolve().parent.parent / "webapp"
state = {"bot_username": None}


@asynccontextmanager
async def lifespan(app: FastAPI):
    tasks = [asyncio.create_task(hub.cleanup_loop())]
    bot = None
    if config.BOT_TOKEN:
        from aiogram import Bot
        from aiogram.client.default import DefaultBotProperties

        from .bot import create_dispatcher, setup_bot

        bot = Bot(config.BOT_TOKEN, default=DefaultBotProperties(parse_mode="HTML"))
        me = await bot.get_me()
        state["bot_username"] = me.username
        await setup_bot(bot)
        dp = create_dispatcher()
        tasks.append(asyncio.create_task(dp.start_polling(bot, handle_signals=False)))
        log.info("Bot @%s ishga tushdi", me.username)
    else:
        log.warning("BOT_TOKEN yo'q — faqat web server ishlaydi")
    yield
    for task in tasks:
        task.cancel()
    if bot:
        await bot.session.close()


app = FastAPI(title="Bunker Mini App", lifespan=lifespan)


@app.get("/api/config")
async def api_config():
    return {"bot_username": state["bot_username"], "dev_mode": config.DEV_MODE}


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
app.mount("/", StaticFiles(directory=WEBAPP_DIR, html=True), name="webapp")
