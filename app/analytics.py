"""Bot statistikasi: odamlar botga kirishdan to'lovgacha qaysi bosqichda to'xtab qolishini ko'rsatadi.

Har bir hodisa (masalan "xona ochdi") bir odam uchun kuniga bir marta yoziladi — shuning uchun
"nechta ODAM" sanaladi, bir odam 10 marta bossa ham 1 ta hisoblanadi. Xonalar va o'yinlar
soni esa alohida hisoblagichda saqlanadi. Adminlar (ADMIN_IDS) hisobga olinmaydi.
"""
from __future__ import annotations

import datetime
import logging
import time

from . import config, payments

log = logging.getLogger("bunker.stats")

TZ = datetime.timezone(datetime.timedelta(hours=5))  # Toshkent

# Voronka bosqichlari tartib bilan: (kalit, nomi)
FUNNEL = [
    ("bot_start", "Botga kirgan"),
    ("app_open", "Mini App ochgan"),
    ("room_create", "Xona ochgan"),
    ("room_join", "Do'stining xonasiga kirgan"),
    ("game_play", "O'yin o'ynagan"),
    ("paywall", "To'lov oynasini ko'rgan"),
    ("buy_click", "\"To'lash\"ni bosgan"),
    ("paid", "To'lagan"),
]
CLIENT_EVENTS = {"paywall"}  # Mini App'dan keladigan hodisalar (boshqasini qabul qilmaymiz)

_ready = False


def _db():
    global _ready
    db = payments._conn()
    if not _ready:
        db.executescript("""
            CREATE TABLE IF NOT EXISTS events (
                user_id INTEGER NOT NULL, event TEXT NOT NULL, day TEXT NOT NULL, ts REAL NOT NULL,
                PRIMARY KEY (user_id, event, day));
            CREATE INDEX IF NOT EXISTS events_ev_day ON events(event, day);
            CREATE TABLE IF NOT EXISTS online_hourly (
                day TEXT NOT NULL, hour INTEGER NOT NULL, n INTEGER NOT NULL, ts REAL NOT NULL,
                PRIMARY KEY (day, hour));
            CREATE TABLE IF NOT EXISTS counters (
                event TEXT NOT NULL, day TEXT NOT NULL, n INTEGER NOT NULL DEFAULT 0,
                PRIMARY KEY (event, day));
        """)
        db.commit()
        _ready = True
    return db


def _today(ts: float | None = None) -> str:
    return datetime.datetime.fromtimestamp(ts or time.time(), TZ).strftime("%Y-%m-%d")


def track(uid: int | None, event: str, count: bool = False):
    """Hodisani yozadi. Xato bo'lsa ham o'yinga xalaqit bermaydi."""
    try:
        if uid in config.ADMIN_IDS:
            return
        day = _today()
        with payments._lock:
            db = _db()
            if uid is not None:
                db.execute("INSERT OR IGNORE INTO events VALUES (?, ?, ?, ?)", (uid, event, day, time.time()))
            if count:
                db.execute("INSERT INTO counters VALUES (?, ?, 1) "
                           "ON CONFLICT(event, day) DO UPDATE SET n = n + 1", (event, day))
            db.commit()
    except Exception:
        log.exception("statistika yozilmadi")


def bump(event: str, uid: int | None = None):
    """Faqat hisoblagich (masalan, o'yinlar soni). Admin boshlagan bo'lsa sanalmaydi."""
    if uid in config.ADMIN_IDS:
        return
    track(None, event, count=True)


def record_online(n: int):
    """Har daqiqada chaqiriladi: har soatning eng ko'p onlayn sonini saqlaydi."""
    try:
        now = datetime.datetime.now(TZ)
        with payments._lock:
            db = _db()
            db.execute("INSERT INTO online_hourly VALUES (?, ?, ?, ?) "
                       "ON CONFLICT(day, hour) DO UPDATE SET n=excluded.n, ts=excluded.ts WHERE excluded.n > n",
                       (now.strftime("%Y-%m-%d"), now.hour, n, time.time()))
            db.commit()
    except Exception:
        log.exception("onlayn soni yozilmadi")


def online_report(snap: dict) -> str:
    """Hozirgi onlayn + bugungi va 7 kunlik rekord + eng qizg'in soatlar."""
    with payments._lock:
        db = _db()
        today = db.execute("SELECT n, hour FROM online_hourly WHERE day=? ORDER BY n DESC, hour LIMIT 1",
                           (_today(),)).fetchone()
        week = db.execute("SELECT n, day, ts FROM online_hourly WHERE day>=? ORDER BY n DESC LIMIT 1",
                          (_since(7),)).fetchone()
        hours = db.execute("SELECT hour, avg(n) a FROM online_hourly WHERE day>=? GROUP BY hour "
                           "HAVING a > 0 ORDER BY a DESC LIMIT 3", (_since(7),)).fetchall()
    days = ["dushanba", "seshanba", "chorshanba", "payshanba", "juma", "shanba", "yakshanba"]
    t = (f"🟢 <b>Hozir onlayn: {snap['total']} kishi</b>\n"
         f"   O'yinda: {snap['in_game']} · Lobbida: {snap['lobby']} · Bosh ekranda: {snap['home']}\n"
         f"   Faol xonalar: {snap['rooms']} (o'yinda {snap['rooms_game']}, lobbida {snap['rooms_lobby']})\n")
    if today:
        t += f"\n📈 Bugungi eng ko'p onlayn: <b>{today[0]}</b> ({today[1]:02d}:00–{(today[1] + 1) % 24:02d}:00)"
    if week:
        d = datetime.datetime.fromtimestamp(week[2], TZ)
        t += f"\n🏆 7 kunlik rekord: <b>{week[0]}</b> ({days[d.weekday()]}, {d:%H:%M})"
    if hours:
        t += "\n⏰ Eng qizg'in soatlar: " + ", ".join(f"{h:02d}:00" for h, _ in hours)
    return t


def _since(days: int | None) -> str:
    if days is None:
        return "0000-00-00"
    return _today(time.time() - (days - 1) * 86400)


def _users(event: str, since: str) -> int:
    return _db().execute("SELECT count(DISTINCT user_id) FROM events WHERE event=? AND day>=?",
                         (event, since)).fetchone()[0]


def _count(event: str, since: str) -> int:
    return _db().execute("SELECT coalesce(sum(n),0) FROM counters WHERE event=? AND day>=?",
                         (event, since)).fetchone()[0]


def report() -> dict:
    periods = {"bugun": 1, "7 kun": 7, "jami": None}
    out = {"funnel": [], "counters": [], "periods": list(periods)}
    with payments._lock:
        for key, name in FUNNEL:
            out["funnel"].append((name, [_users(key, _since(d)) for d in periods.values()]))
        for key, name in (("room", "Ochilgan xonalar"), ("game", "Boshlangan o'yinlar")):
            out["counters"].append((name, [_count(key, _since(d)) for d in periods.values()]))
        db = _db()
        pay = []
        for d in periods.values():
            since_ts = time.time() - d * 86400 if d else 0
            pay.append(db.execute("SELECT count(*), coalesce(sum(stars),0) FROM payments "
                                  "WHERE refunded=0 AND created>=?", (since_ts,)).fetchone())
        out["payments"] = pay
        out["refunds"] = db.execute("SELECT count(*) FROM payments WHERE refunded=1").fetchone()[0]
        out["active"] = db.execute("SELECT count(*) FROM passes WHERE until>?", (time.time(),)).fetchone()[0]
    return out


def format_report() -> str:
    from html import escape

    r = report()
    w = 26

    def row(name: str, vals) -> str:
        return f"{name[:w]:<{w}}" + "".join(f"{v:>7}" for v in vals)

    lines = [f"{'':<{w}}" + "".join(f"{p:>7}" for p in r["periods"])]
    lines += [row(n, v) for n, v in r["funnel"]]
    lines.append("")
    lines += [row(n, v) for n, v in r["counters"]]
    lines.append(row("To'lovlar (ta)", [p[0] for p in r["payments"]]))
    lines.append(row("Tushgan ⭐", [p[1] for p in r["payments"]]))

    # Konversiya — eng muhim raqamlar (jami bo'yicha)
    f = {n: v[2] for n, v in r["funnel"]}
    def pct(a, b):
        return f"{a * 100 / b:.0f}%" if b else "—"
    seen, click, paid = f["To'lov oynasini ko'rgan"], f["\"To'lash\"ni bosgan"], f["To'lagan"]
    total_stars = r["payments"][2][1]

    text = "📊 <b>Statistika</b> (odamlar soni)\n<pre>" + escape("\n".join(lines), quote=False) + "</pre>\n"
    text += (
        f"<b>Konversiya (jami):</b>\n"
        f"• To'lov oynasini ko'rganlardan \"To'lash\"ni bosgan: <b>{pct(click, seen)}</b>\n"
        f"• \"To'lash\"ni bosganlardan to'lagan: <b>{pct(paid, click)}</b>\n"
        f"• Botga kirganlardan to'lagan: <b>{pct(paid, f['Botga kirgan'])}</b>\n\n"
        f"💰 Jami: {total_stars} ⭐ ≈ ${total_stars * 0.013:.2f} sizga (taxminan, komissiyalardan keyin)\n"
        f"Faol ruxsatlar: {r['active']} · Qaytarilgan to'lovlar: {r['refunds']}"
    )
    if click and paid / click < 0.5:
        text += ("\n\n💡 \"To'lash\"ni bosganlarning yarmidan kami to'lagan — "
                 "odamlar Stars sotib olishda qiynalayotgan bo'lishi mumkin.")
    return text
