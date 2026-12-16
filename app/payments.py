"""Telegram Stars to'lovlari: 24 soatlik "xona ochish ruxsati".

Ma'lumotlar SQLite faylida saqlanadi (data/bunker.db), shuning uchun server
qayta ishga tushsa ham to'lagan odamning ruxsati yo'qolmaydi.
"""
from __future__ import annotations

import logging
import sqlite3
import threading
import time
from pathlib import Path

from . import config

log = logging.getLogger("bunker.pay")

_lock = threading.Lock()
_db: sqlite3.Connection | None = None
bot = None  # main.run_bot() ichida o'rnatiladi

PAYLOAD_PREFIX = "pass"


def _conn() -> sqlite3.Connection:
    global _db
    if _db is None:
        path = Path(config.DATA_DIR)
        path.mkdir(parents=True, exist_ok=True)
        _db = sqlite3.connect(path / "bunker.db", check_same_thread=False)
        _db.executescript("""
            CREATE TABLE IF NOT EXISTS passes (user_id INTEGER PRIMARY KEY, until REAL NOT NULL);
            CREATE TABLE IF NOT EXISTS trials (user_id INTEGER PRIMARY KEY, used_at REAL NOT NULL);
            CREATE TABLE IF NOT EXISTS payments (
                charge_id TEXT PRIMARY KEY, user_id INTEGER NOT NULL, stars INTEGER NOT NULL,
                hours REAL NOT NULL, created REAL NOT NULL, refunded INTEGER NOT NULL DEFAULT 0);
            CREATE TABLE IF NOT EXISTS creates (user_id INTEGER NOT NULL, ts REAL NOT NULL);
            CREATE INDEX IF NOT EXISTS creates_uid ON creates(user_id, ts);
            CREATE TABLE IF NOT EXISTS tickets (
                chat_id INTEGER NOT NULL, message_id INTEGER NOT NULL, user_id INTEGER NOT NULL,
                created REAL NOT NULL, PRIMARY KEY (chat_id, message_id));
        """)
        _db.commit()
    return _db


def pass_until(uid: int) -> float:
    with _lock:
        row = _conn().execute("SELECT until FROM passes WHERE user_id=?", (uid,)).fetchone()
    return row[0] if row else 0.0


def trial_available(uid: int) -> bool:
    if not config.FREE_FIRST_ROOM:
        return False
    with _lock:
        row = _conn().execute("SELECT 1 FROM trials WHERE user_id=?", (uid,)).fetchone()
    return row is None


def has_pass(uid: int) -> bool:
    return pass_until(uid) > time.time()


def access_info(uid: int) -> dict:
    """Mini App'ga yuboriladigan holat."""
    if not config.PAYMENTS_ENABLED or uid in config.ADMIN_IDS:
        # Adminlar (ADMIN_IDS) hech qachon to'lamaydi — cheksiz
        return {"type": "access", "enabled": False}
    until = pass_until(uid)
    return {
        "type": "access",
        "enabled": True,
        "until": until if until > time.time() else 0,
        "trial": trial_available(uid),
        "price": config.PASS_PRICE_STARS,
        "hours": config.PASS_HOURS,
    }


def _log_create(uid: int):
    with _lock:
        _conn().execute("INSERT INTO creates VALUES (?, ?)", (uid, time.time()))
        _conn().commit()


def consume_create(uid: int) -> bool:
    """Xona ochishga ruxsat bormi? Bepul birinchi xona shu yerda sarflanadi."""
    if not config.PAYMENTS_ENABLED or uid in config.ADMIN_IDS:
        return True
    if has_pass(uid):
        _log_create(uid)
        return True
    if trial_available(uid):
        with _lock:
            _conn().execute("INSERT OR IGNORE INTO trials VALUES (?, ?)", (uid, time.time()))
            _conn().commit()
        log.info("user %s bepul birinchi xonani ishlatdi", uid)
        return True
    return False


def make_payload(uid: int) -> str:
    return f"{PAYLOAD_PREFIX}:{uid}:{config.PASS_PRICE_STARS}:{config.PASS_HOURS:g}"


def check_payload(payload: str, uid: int, amount: int, currency: str) -> bool:
    try:
        prefix, puid, price, _hours = payload.split(":")
        return (prefix == PAYLOAD_PREFIX and int(puid) == uid and currency == "XTR"
                and int(price) == amount and amount > 0)
    except ValueError:
        return False


def grant(uid: int, charge_id: str, stars: int, payload: str) -> float:
    """To'lov muvaffaqiyatli bo'ldi — ruxsatni uzaytiramiz. Bir to'lov ikki marta hisoblanmaydi."""
    try:
        hours = float(payload.split(":")[3])
    except (IndexError, ValueError):
        hours = config.PASS_HOURS
    now = time.time()
    with _lock:
        db = _conn()
        if db.execute("SELECT 1 FROM payments WHERE charge_id=?", (charge_id,)).fetchone():
            row = db.execute("SELECT until FROM passes WHERE user_id=?", (uid,)).fetchone()
            return row[0] if row else 0.0
        row = db.execute("SELECT until FROM passes WHERE user_id=?", (uid,)).fetchone()
        start = max(now, row[0] if row else 0.0)
        until = start + hours * 3600
        db.execute("INSERT INTO payments VALUES (?, ?, ?, ?, ?, 0)", (charge_id, uid, stars, hours, now))
        db.execute("INSERT INTO passes VALUES (?, ?) ON CONFLICT(user_id) DO UPDATE SET until=excluded.until",
                   (uid, until))
        db.commit()
    log.info("💰 user %s %s⭐ to'ladi, ruxsat %s gacha", uid, stars, time.strftime("%d.%m %H:%M", time.localtime(until)))
    return until


def find_payment(charge_id: str) -> tuple | None:
    with _lock:
        return _conn().execute(
            "SELECT user_id, stars, hours, refunded FROM payments WHERE charge_id=?", (charge_id,)).fetchone()


def mark_refunded(charge_id: str):
    """Qaytarilgan to'lovning vaqtini ruxsatdan ayiramiz."""
    with _lock:
        db = _conn()
        row = db.execute("SELECT user_id, hours, refunded FROM payments WHERE charge_id=?", (charge_id,)).fetchone()
        if not row or row[2]:
            return
        uid, hours, _ = row
        db.execute("UPDATE payments SET refunded=1 WHERE charge_id=?", (charge_id,))
        db.execute("UPDATE passes SET until=max(?, until-?) WHERE user_id=?", (time.time(), hours * 3600, uid))
        db.commit()


def last_payment(uid: int) -> tuple | None:
    """Oxirgi qaytarilmagan to'lov: (charge_id, stars, created)."""
    with _lock:
        return _conn().execute(
            "SELECT charge_id, stars, created FROM payments WHERE user_id=? AND refunded=0 "
            "ORDER BY created DESC LIMIT 1", (uid,)).fetchone()


def created_since(uid: int, ts: float) -> int:
    with _lock:
        return _conn().execute("SELECT count(*) FROM creates WHERE user_id=? AND ts>=?", (uid, ts)).fetchone()[0]


def save_ticket(chat_id: int, message_id: int, uid: int):
    with _lock:
        _conn().execute("INSERT OR REPLACE INTO tickets VALUES (?, ?, ?, ?)", (chat_id, message_id, uid, time.time()))
        _conn().commit()


def ticket_user(chat_id: int, message_id: int) -> int | None:
    with _lock:
        row = _conn().execute("SELECT user_id FROM tickets WHERE chat_id=? AND message_id=?",
                              (chat_id, message_id)).fetchone()
    return row[0] if row else None


def stats() -> dict:
    with _lock:
        db = _conn()
        n, total = db.execute("SELECT count(*), coalesce(sum(stars),0) FROM payments WHERE refunded=0").fetchone()
        day = db.execute("SELECT count(*), coalesce(sum(stars),0) FROM payments WHERE refunded=0 AND created>?",
                         (time.time() - 86400,)).fetchone()
        active = db.execute("SELECT count(*) FROM passes WHERE until>?", (time.time(),)).fetchone()[0]
    return {"count": n, "stars": total, "day_count": day[0], "day_stars": day[1], "active": active}


async def create_invoice_link(uid: int, lang: str) -> str:
    from aiogram.types import LabeledPrice

    if bot is None:
        raise RuntimeError("bot not ready")
    hours = f"{config.PASS_HOURS:g}"
    title, desc = {
        "ru": (f"Бункер: {hours} ч без ограничений",
               f"Создавайте сколько угодно комнат в течение {hours} часов. Друзья заходят бесплатно."),
        "en": (f"Bunker: {hours}h unlimited",
               f"Create as many rooms as you like for {hours} hours. Friends join for free."),
    }.get(lang, (f"Bunker: {hours} soat cheksiz",
                 f"{hours} soat davomida xohlagancha xona oching. Do'stlaringiz bepul qo'shiladi."))
    return await bot.create_invoice_link(
        title=title,
        description=desc,
        payload=make_payload(uid),
        currency="XTR",
        prices=[LabeledPrice(label=title, amount=config.PASS_PRICE_STARS)],
    )
