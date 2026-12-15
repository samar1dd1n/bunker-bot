"""Bunker o'yinining logikasi. Tarmoq bilan ishlamaydi — faqat holat va qoidalar."""
from __future__ import annotations

import random
import string
import time
from collections import Counter
from dataclasses import dataclass, field

from . import cards as C

LANG_IDX = {lang: i for i, lang in enumerate(C.LANGS)}


class GameError(Exception):
    """Frontend tarjima qiladigan xato kodi bilan."""

    def __init__(self, code: str):
        super().__init__(code)
        self.code = code


def _loc(triple) -> dict[str, str]:
    return {lang: triple[i] for lang, i in LANG_IDX.items()}


def _age_text(age: int) -> dict[str, str]:
    if age % 10 == 1 and age % 100 != 11:
        ru = "год"
    elif 2 <= age % 10 <= 4 and not 12 <= age % 100 <= 14:
        ru = "года"
    else:
        ru = "лет"
    return {"uz": f"{age} yosh", "ru": f"{age} {ru}", "en": f"{age} y.o."}


def generate_character(rng: random.Random, used: dict[str, set]) -> dict[str, dict[str, str]]:
    """Bitta o'yinchi uchun tasodifiy kartalar. Kasb, bagaj va faktlar takrorlanmaydi."""

    def pick(name: str, pool: list):
        taken = used.setdefault(name, set())
        free = [i for i in range(len(pool)) if i not in taken] or list(range(len(pool)))
        i = rng.choice(free)
        taken.add(i)
        return pool[i]

    gender = _loc(rng.choice(C.GENDERS))
    age = _age_text(rng.randint(18, 80))
    bio = {lang: f"{gender[lang]}, {age[lang]}" for lang in C.LANGS}
    return {
        "profession": _loc(pick("profession", C.PROFESSIONS)),
        "bio": bio,
        "health": _loc(rng.choice(C.HEALTH)),
        "hobby": _loc(pick("hobby", C.HOBBIES)),
        "phobia": _loc(rng.choice(C.PHOBIAS)),
        "baggage": _loc(pick("baggage", C.BAGGAGE)),
        "fact": _loc(pick("fact", C.FACTS)),
    }


@dataclass
class Player:
    id: int
    name: str
    cards: dict[str, dict[str, str]] = field(default_factory=dict)
    revealed: list[str] = field(default_factory=list)
    alive: bool = True
    online: bool = True
    revealed_this_round: bool = False
    vote: int | None = None


@dataclass
class Room:
    code: str
    host_id: int
    min_players: int = 4
    max_players: int = 16
    players: dict[int, Player] = field(default_factory=dict)
    phase: str = "lobby"  # lobby | reveal | vote | finished
    round: int = 0
    seats: int = 0
    catastrophe: dict | None = None
    duration: dict | None = None
    bunker_size: dict | None = None
    bunker_features: list[dict] = field(default_factory=list)
    vote_candidates: list[int] = field(default_factory=list)
    revote: bool = False
    last_result: dict | None = None
    result_seq: int = 0
    log: list[dict] = field(default_factory=list)
    chat: list[dict] = field(default_factory=list)
    chat_seq: int = 0
    updated_at: float = field(default_factory=time.time)
    rng: random.Random = field(default_factory=random.Random)

    # ---------- yordamchi ----------
    def touch(self):
        self.updated_at = time.time()

    def _event(self, key: str, **params):
        self.log.append({"key": key, **params})
        self.log = self.log[-40:]

    def alive_players(self) -> list[Player]:
        return [p for p in self.players.values() if p.alive]

    def _get(self, user_id: int) -> Player:
        p = self.players.get(user_id)
        if not p:
            raise GameError("not_in_room")
        return p

    def _require_host(self, user_id: int):
        if user_id != self.host_id:
            raise GameError("only_host")

    # ---------- lobby ----------
    def join(self, user_id: int, name: str) -> Player:
        if user_id in self.players:
            p = self.players[user_id]
            p.online = True
            p.name = name or p.name
            return p
        if self.phase != "lobby":
            raise GameError("game_started")
        if len(self.players) >= self.max_players:
            raise GameError("room_full")
        p = Player(id=user_id, name=name)
        self.players[user_id] = p
        self._event("joined", name=name)
        self.touch()
        return p

    def leave(self, user_id: int) -> bool:
        """True qaytsa — xona bo'sh qoldi va o'chirilishi kerak."""
        p = self.players.get(user_id)
        if not p:
            return not self.players
        if self.phase == "lobby" or self.phase == "finished":
            del self.players[user_id]
            self._event("left", name=p.name)
        else:
            p.online = False
        if not any(pl.online for pl in self.players.values()):
            return True
        if user_id == self.host_id:
            online = [pl for pl in self.players.values() if pl.online]
            self.host_id = online[0].id
            self._event("new_host", name=online[0].name)
        self.touch()
        return False

    def transfer_host(self) -> bool:
        """Boshlovchi oflayn bo'lsa, boshlovchilikni onlayn o'yinchiga beradi."""
        host = self.players.get(self.host_id)
        if host and host.online:
            return False
        online = [p for p in self.players.values() if p.online]
        if not online:
            return False
        self.host_id = online[0].id
        self._event("new_host", name=online[0].name)
        self.touch()
        return True

    def kick(self, host_id: int, target_id: int):
        self._require_host(host_id)
        if self.phase != "lobby":
            raise GameError("game_started")
        if target_id == host_id or target_id not in self.players:
            raise GameError("bad_target")
        p = self.players.pop(target_id)
        self._event("kicked", name=p.name)
        self.touch()

    def start(self, user_id: int):
        self._require_host(user_id)
        if self.phase not in ("lobby", "finished"):
            raise GameError("game_started")
        if self.phase == "finished":
            # Qayta o'yin: oflayn o'yinchilarni olib tashlaymiz
            self.players = {pid: p for pid, p in self.players.items() if p.online}
        if len(self.players) < self.min_players:
            raise GameError("not_enough_players")

        rng = self.rng
        self.catastrophe = rng.choice(C.CATASTROPHES)
        self.duration = _loc(rng.choice(C.DURATIONS))
        self.bunker_size = _loc(rng.choice(C.BUNKER_SIZES))
        self.bunker_features = [_loc(f) for f in rng.sample(C.BUNKER_FEATURES, 3)]
        self.seats = seats_for(len(self.players))
        used: dict[str, set] = {}
        for p in self.players.values():
            p.cards = generate_character(rng, used)
            p.revealed = []
            p.alive = True
            p.vote = None
            p.revealed_this_round = False
        self.round = 1
        self.phase = "reveal"
        self.last_result = None
        self.log = []
        self._event("game_started", seats=self.seats)
        self.touch()

    # ---------- raund: kartani ochish ----------
    def reveal(self, user_id: int, attr: str):
        p = self._get(user_id)
        if self.phase != "reveal":
            raise GameError("wrong_phase")
        if not p.alive:
            raise GameError("eliminated")
        if attr not in C.ATTRIBUTES:
            raise GameError("bad_card")
        if p.revealed_this_round:
            raise GameError("already_revealed")
        if attr in p.revealed:
            raise GameError("already_open")
        if self.round == 1 and attr != "profession":
            raise GameError("profession_first")
        p.revealed.append(attr)
        p.revealed_this_round = True
        self._event("revealed", name=p.name, attr=attr)
        self.touch()

    def all_revealed(self) -> bool:
        return all(
            p.revealed_this_round or len(p.revealed) == len(C.ATTRIBUTES)
            for p in self.alive_players()
        )

    # ---------- ovoz berish ----------
    def start_vote(self, user_id: int):
        self._require_host(user_id)
        if self.phase != "reveal":
            raise GameError("wrong_phase")
        self.phase = "vote"
        self.revote = False
        self.vote_candidates = [p.id for p in self.alive_players()]
        for p in self.players.values():
            p.vote = None
        self._event("vote_started")
        self.touch()

    def vote(self, user_id: int, target_id: int) -> bool:
        """Ovoz qabul qiladi. True — hamma ovoz berdi va natija hisoblandi."""
        p = self._get(user_id)
        if self.phase != "vote":
            raise GameError("wrong_phase")
        if not p.alive:
            raise GameError("eliminated")
        if target_id == user_id:
            raise GameError("self_vote")
        if target_id not in self.vote_candidates:
            raise GameError("bad_target")
        p.vote = target_id
        self.touch()
        voters = [pl for pl in self.alive_players() if pl.online]
        if voters and all(pl.vote is not None for pl in voters):
            self._resolve_vote()
            return True
        return False

    def check_vote(self):
        """O'yinchi chiqib ketganda: qolgan onlayn o'yinchilar ovoz bergan bo'lsa — yakunlaymiz."""
        if self.phase != "vote":
            return
        voters = [p for p in self.alive_players() if p.online]
        if voters and all(p.vote is not None for p in voters):
            self._resolve_vote()

    def force_resolve(self, user_id: int):
        self._require_host(user_id)
        if self.phase != "vote":
            raise GameError("wrong_phase")
        if not any(p.vote is not None for p in self.alive_players()):
            raise GameError("no_votes")
        self._resolve_vote()

    def _resolve_vote(self):
        counts = Counter(p.vote for p in self.alive_players() if p.vote is not None)
        top = max(counts.values())
        leaders = [pid for pid, n in counts.items() if n == top]

        if len(leaders) > 1 and not self.revote:
            # Durang: faqat tenglashganlar orasida qayta ovoz berish
            self.revote = True
            self.vote_candidates = leaders
            for p in self.players.values():
                p.vote = None
            self.result_seq += 1
            self.last_result = {"id": self.result_seq, "counts": dict(counts), "eliminated": None, "tie": leaders}
            self._event("tie", names=[self.players[i].name for i in leaders])
            self.touch()
            return

        out_id = self.rng.choice(leaders) if len(leaders) > 1 else leaders[0]
        out = self.players[out_id]
        out.alive = False
        out.revealed = list(C.ATTRIBUTES)  # chiqqan o'yinchining kartalari ochiladi
        self.result_seq += 1
        self.last_result = {
            "id": self.result_seq,
            "counts": dict(counts),
            "eliminated": out_id,
            "random": len(leaders) > 1,
        }
        self._event("eliminated", name=out.name)

        if len(self.alive_players()) <= self.seats:
            self.phase = "finished"
            for p in self.players.values():
                p.revealed = list(C.ATTRIBUTES)
            self._event("finished")
        else:
            self.round += 1
            self.phase = "reveal"
            self.revote = False
            self.vote_candidates = []
            for p in self.players.values():
                p.vote = None
                p.revealed_this_round = False
        self.touch()

    # ---------- chat ----------
    def add_chat(self, user_id: int, text: str) -> dict:
        p = self._get(user_id)
        text = " ".join(str(text).split())[:300]
        if not text:
            raise GameError("empty_message")
        self.chat_seq += 1
        msg = {"id": self.chat_seq, "uid": p.id, "name": p.name, "text": text,
               "ts": int(time.time())}
        self.chat.append(msg)
        self.chat = self.chat[-100:]
        self.touch()
        return msg

    # ---------- har bir o'yinchiga alohida holat ----------
    def view(self, viewer_id: int, lang: str) -> dict:
        lang = lang if lang in LANG_IDX else "uz"
        me = self.players.get(viewer_id)
        li = LANG_IDX[lang]

        def tr(d):
            return d[lang] if d else None

        players = []
        for p in self.players.values():
            players.append({
                "id": p.id,
                "name": p.name,
                "alive": p.alive,
                "online": p.online,
                "is_host": p.id == self.host_id,
                "revealed": {a: p.cards[a][lang] for a in p.revealed if a in p.cards},
                "revealed_this_round": p.revealed_this_round,
                "voted": p.vote is not None,
            })

        data = {
            "code": self.code,
            "phase": self.phase,
            "round": self.round,
            "seats": self.seats,
            "host_id": self.host_id,
            "me": viewer_id,
            "min_players": self.min_players,
            "max_players": self.max_players,
            "players": players,
            "log": self.log[-15:],
            "chat": self.chat[-60:],
            "all_revealed": self.all_revealed() if self.phase == "reveal" else False,
        }
        if self.catastrophe:
            data["catastrophe"] = {
                "title": self.catastrophe["title"][li],
                "text": self.catastrophe["text"][li],
            }
            data["bunker"] = {
                "duration": tr(self.duration),
                "size": tr(self.bunker_size),
                "features": [tr(f) for f in self.bunker_features],
            }
        if me and me.cards:
            data["my_cards"] = {a: me.cards[a][lang] for a in C.ATTRIBUTES}
            data["my_revealed"] = me.revealed
            data["my_alive"] = me.alive
            data["my_revealed_this_round"] = me.revealed_this_round
        if self.phase == "vote":
            voters = [p for p in self.alive_players() if p.online]
            data["vote"] = {
                "candidates": self.vote_candidates,
                "revote": self.revote,
                "my_vote": me.vote if me else None,
                "voted": sum(1 for p in voters if p.vote is not None),
                "total": len(voters),
            }
        if self.last_result:
            data["last_result"] = self.last_result
        return data


def seats_for(n: int) -> int:
    """Bunkerdagi joylar: 4 kishigacha — yarmi, 5 va undan ko'p — 25% (yaxlitlab), kamida 1."""
    if n <= 4:
        return max(1, n // 2)
    return max(1, int(n * 0.25 + 0.5))


def new_code(existing) -> str:
    alphabet = string.ascii_uppercase.replace("O", "").replace("I", "") + "23456789"
    while True:
        code = "".join(random.choices(alphabet, k=5))
        if code not in existing:
            return code
