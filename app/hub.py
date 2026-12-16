"""Xonalar va WebSocket ulanishlarini boshqaradi."""
from __future__ import annotations

import asyncio
import logging
import time

from fastapi import WebSocket

from . import analytics, config, payments
from .game.engine import GameError, Room, new_code

log = logging.getLogger("bunker.hub")

# Mini App yopilganda (masalan, taklif yuborish uchun) o'yinchi darhol chiqarilmaydi
HOST_GRACE_SECONDS = 60          # boshlovchi shuncha vaqt oflayn bo'lsa — boshlovchilik boshqaga o'tadi
OFFLINE_GRACE_SECONDS = 15 * 60  # o'yinchi shuncha vaqt oflayn bo'lsa — xonadan chiqariladi
ABANDONED_ROOM_SECONDS = 20 * 60 # hech kim onlayn bo'lmagan xona shuncha vaqtdan keyin o'chiriladi


def clean_name(raw) -> str | None:
    """Nik: 2–20 belgi, ortiqcha bo'shliqlar va boshqaruv belgilari olib tashlanadi."""
    if not isinstance(raw, str):
        return None
    name = " ".join("".join(ch for ch in raw if ch.isprintable()).split())[:20]
    return name if len(name) >= 2 else None


class Conn:
    def __init__(self, ws: WebSocket, user: dict):
        self.ws = ws
        self.user = user
        self.lang = user.get("lang") if user.get("lang") in ("uz", "ru", "en") else "uz"
        self.last_chat = 0.0
        # Spamdan himoya: 10 soniyada 60 tadan ortiq buyruq yuborilsa, ortiqchasi rad etiladi
        self.window_start = 0.0
        self.window_count = 0
        self.last_buy = 0.0

    def allow(self) -> bool:
        now = time.time()
        if now - self.window_start > 10:
            self.window_start, self.window_count = now, 0
        self.window_count += 1
        return self.window_count <= 60


class Hub:
    def __init__(self):
        self.rooms: dict[str, Room] = {}
        self.user_room: dict[int, str] = {}
        self.conns: dict[int, Conn] = {}
        self._offline_tasks: dict[int, asyncio.Task] = {}

    # ---------- ulanish ----------
    async def connect(self, conn: Conn):
        uid = conn.user["id"]
        old = self.conns.get(uid)
        if old and old.ws is not conn.ws:
            try:
                await old.ws.close(code=4000)
            except Exception:
                pass
        self.conns[uid] = conn
        analytics.track(uid, "app_open")
        task = self._offline_tasks.pop(uid, None)
        if task:
            task.cancel()
        room = self._room_of(uid)
        if room:
            p = room.players.get(uid)
            if p:
                p.online = True
            await self.broadcast(room)
        else:
            await self.send(uid, {"type": "state", "data": None})
        await self.send_access(uid)

    async def send_access(self, uid: int):
        """Xona ochish ruxsati holatini (to'lov, bepul xona) Mini App'ga yuboradi."""
        try:
            await self.send(uid, payments.access_info(uid))
        except Exception:
            log.exception("access info")

    async def disconnect(self, conn: Conn):
        uid = conn.user["id"]
        if self.conns.get(uid) is not conn:
            return  # bu foydalanuvchi boshqa oynadan qayta ulangan
        del self.conns[uid]
        room = self._room_of(uid)
        if not room:
            return
        p = room.players.get(uid)
        if p:
            p.online = False
            room.check_vote()
        await self.broadcast(room)
        self._offline_tasks[uid] = asyncio.create_task(self._drop_later(uid))

    async def _drop_later(self, uid: int):
        try:
            await asyncio.sleep(HOST_GRACE_SECONDS)
            room = self._room_of(uid)
            if uid not in self.conns and room and room.host_id == uid and room.transfer_host():
                await self.broadcast(room)
            await asyncio.sleep(OFFLINE_GRACE_SECONDS - HOST_GRACE_SECONDS)
        except asyncio.CancelledError:
            return
        self._offline_tasks.pop(uid, None)
        if uid in self.conns:
            return
        await self._leave(uid)

    # ---------- yordamchi ----------
    def _room_of(self, uid: int) -> Room | None:
        code = self.user_room.get(uid)
        room = self.rooms.get(code) if code else None
        if code and (not room or uid not in room.players):
            # xona o'chgan yoki o'yinchi undan chiqarilgan ("Yana o'ynash"da oflayn bo'lgan va h.k.)
            self.user_room.pop(uid, None)
            return None
        return room

    async def send(self, uid: int, msg: dict):
        conn = self.conns.get(uid)
        if not conn:
            return
        try:
            await conn.ws.send_json(msg)
        except Exception:
            pass

    def _in_room(self, uid: int, room: Room) -> bool:
        """O'yinchi hozir aynan shu xonadami? (O'yin o'rtasida chiqib, boshqa xonaga o'tgan bo'lishi mumkin.)"""
        return self.user_room.get(uid) == room.code

    async def broadcast(self, room: Room):
        for uid in list(room.players):
            # Chiqib ketgan (lekin eski o'yinda "oflayn" bo'lib qolgan) o'yinchiga eski xona yuborilmaydi
            if not self._in_room(uid, room):
                continue
            conn = self.conns.get(uid)
            if conn:
                await self.send(uid, {"type": "state", "data": room.view(uid, conn.lang)})

    async def _leave(self, uid: int, explicit: bool = False):
        room = self._room_of(uid)
        if not room:
            return
        who = room.players[uid].name if uid in room.players else uid
        empty = room.leave(uid)
        if explicit:
            log.info("room %s: %s chiqib ketdi", room.code, who)
        if explicit or uid not in room.players:
            self.user_room.pop(uid, None)
        room.check_vote()
        if empty:
            for pid in list(room.players):
                # Faqat shu xonada qolganlarni — boshqa xonaga o'tganlarga tegmaymiz
                if self._in_room(pid, room):
                    self.user_room.pop(pid, None)
            self.rooms.pop(room.code, None)
            log.info("room %s closed", room.code)
        else:
            await self.broadcast(room)

    # ---------- buyruqlar ----------
    async def handle(self, conn: Conn, msg: dict):
        uid = conn.user["id"]
        t = msg.get("type")
        if not conn.allow():
            raise GameError("too_fast")
        if t in ("create", "join", "rename") and msg.get("name") is not None and not clean_name(msg.get("name")):
            raise GameError("bad_name")
        name = clean_name(msg.get("name")) or conn.user["name"][:20]

        if t == "lang":
            if msg.get("lang") in ("uz", "ru", "en"):
                conn.lang = msg["lang"]
            room = self._room_of(uid)
            if room:
                await self.send(uid, {"type": "state", "data": room.view(uid, conn.lang)})
            return

        if t == "ping":
            await self.send(uid, {"type": "pong"})
            return

        if t == "track":
            if msg.get("event") in analytics.CLIENT_EVENTS:
                analytics.track(uid, msg["event"])
            return

        if t == "buy":
            # To'lov oynasini tez-tez yaratish Telegram limitiga urilmasin
            if time.time() - conn.last_buy < 3:
                raise GameError("too_fast")
            conn.last_buy = time.time()
            analytics.track(uid, "buy_click")
            try:
                link = await payments.create_invoice_link(uid, conn.lang)
            except Exception as e:
                log.warning("invoice yaratib bo'lmadi: %s", e)
                raise GameError("pay_unavailable")
            await self.send(uid, {"type": "invoice", "link": link})
            return

        if t == "access":
            await self.send_access(uid)
            return

        if t == "create":
            if not payments.consume_create(uid):
                await self.send_access(uid)
                analytics.track(uid, "paywall")
                raise GameError("need_pass")
            await self._leave(uid)
            code = new_code(self.rooms)
            room = Room(code=code, host_id=uid,
                        min_players=config.MIN_PLAYERS, max_players=config.MAX_PLAYERS)
            room.join(uid, name)
            self.rooms[code] = room
            self.user_room[uid] = code
            log.info("room %s created by %s", code, uid)
            analytics.track(uid, "room_create", count=False)
            analytics.bump("room", uid)
            await self.broadcast(room)
            await self.send_access(uid)
            return

        if t == "join":
            code = str(msg.get("code", "")).strip().upper()
            room = self.rooms.get(code)
            if not room:
                raise GameError("room_not_found")
            current = self._room_of(uid)
            if current and current.code != code:
                await self._leave(uid)
            room.join(uid, name)
            self.user_room[uid] = code
            log.info("room %s: %s kirdi (%d kishi)", code, room.players[uid].name, len(room.players))
            if room.host_id != uid:
                analytics.track(uid, "room_join")
            await self.broadcast(room)
            return

        if t == "leave":
            await self._leave(uid, explicit=True)
            await self.send(uid, {"type": "state", "data": None})
            return

        room = self._room_of(uid)
        if not room:
            raise GameError("not_in_room")

        if t == "rename":
            room.rename(uid, name)
            await self.broadcast(room)
            return

        if t == "chat":
            now = time.time()
            if now - conn.last_chat < 0.6:
                raise GameError("too_fast")
            conn.last_chat = now
            msg = room.add_chat(uid, msg.get("text", ""))
            for pid in list(room.players):
                await self.send(pid, {"type": "chat", "msg": msg})
            return

        if t == "start":
            room.start(uid)
            log.info("room %s: o'yin boshlandi, %d o'yinchi, %d joy", room.code, len(room.players), room.seats)
            for pid in room.players:
                analytics.track(pid, "game_play")
            analytics.bump("game", room.host_id)
        elif t == "reveal":
            room.reveal(uid, str(msg.get("attr")))
        elif t == "start_vote":
            room.start_vote(uid)
        elif t == "vote":
            room.vote(uid, int(msg.get("target", 0)))
        elif t == "special":
            res = room.use_special(uid, msg.get("target"), msg.get("attr"))
            log.info("room %s: %s maxsus kartani ishlatdi: %s", room.code, room.players[uid].name, res.get("card"))
        elif t == "end_vote":
            room.force_resolve(uid)
        elif t == "kick":
            target = int(msg.get("target", 0))
            in_this_room = self._in_room(target, room)
            room.kick(uid, target)
            if in_this_room:
                self.user_room.pop(target, None)
                await self.send(target, {"type": "kicked"})
                await self.send(target, {"type": "state", "data": None})
        else:
            raise GameError("unknown_command")
        await self.broadcast(room)

    # ---------- eski xonalarni tozalash ----------
    def online_snapshot(self) -> dict:
        """Hozir Mini App'ni ochib turganlar: o'yinda, lobbida yoki bosh ekranda."""
        in_game = lobby = 0
        rooms_game = rooms_lobby = 0
        for room in self.rooms.values():
            on = sum(1 for uid, p in room.players.items() if uid in self.conns and p.online)
            if not on:
                continue
            if room.phase in ("reveal", "vote"):
                in_game += on; rooms_game += 1
            else:
                lobby += on; rooms_lobby += 1
        total = len(self.conns)
        return {"total": total, "in_game": in_game, "lobby": lobby,
                "home": max(0, total - in_game - lobby),
                "rooms": rooms_game + rooms_lobby, "rooms_game": rooms_game, "rooms_lobby": rooms_lobby}

    async def cleanup_loop(self):
        while True:
            await asyncio.sleep(60)
            analytics.record_online(len(self.conns))
            now = time.time()
            limit = now - config.ROOM_TTL_HOURS * 3600
            for code, room in list(self.rooms.items()):
                nobody = not any(uid in self.conns for uid in room.players)
                if room.updated_at < limit or (nobody and room.updated_at < now - ABANDONED_ROOM_SECONDS):
                    for pid in room.players:
                        if self.user_room.get(pid) == code:
                            self.user_room.pop(pid, None)
                    self.rooms.pop(code, None)
                    log.info("room %s expired", code)


hub = Hub()
