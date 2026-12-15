"""Telegram bot (aiogram 3): Mini App'ni ochish tugmalari va taklif linklari."""
import logging

from aiogram import Bot, Dispatcher, F, Router
from aiogram.filters import Command, CommandObject, CommandStart
from aiogram.types import (
    BotCommand,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    MenuButtonWebApp,
    Message,
    WebAppInfo,
)

from . import config

log = logging.getLogger("bunker.bot")
router = Router()

TEXTS = {
    "uz": {
        "welcome": "☢️ <b>Bunker</b> o'yiniga xush kelibsiz!\n\nDunyoda falokat yuz berdi. Bunkerga hamma sig'maydi — "
                   "kim qolishini ovoz berib hal qilasiz.\n\nXona oching va do'stlaringizga taklif linkini yuboring.",
        "open": "🎮 O'yinni ochish",
        "join": "🚪 {code} xonasiga kirish",
        "invited": "Sizni <b>{code}</b> xonasiga taklif qilishdi. Kirish uchun tugmani bosing 👇",
        "rules": "📜 <b>Qoidalar</b>\n\n"
                 "1. Har bir o'yinchi tasodifiy kartalar oladi: kasb, biologiya, sog'liq, hobbi, fobiya, bagaj, fakt.\n"
                 "2. Har raundda har kim bitta kartasini ochadi (1-raundda — kasb).\n"
                 "3. Muhokamadan so'ng ovoz beriladi — eng ko'p ovoz olgan o'yinchi chiqariladi.\n"
                 "4. Durang bo'lsa — tenglashganlar orasida qayta ovoz beriladi.\n"
                 "★ Har kimda bitta maxsus karta bor, uni o'yinda bir marta ishlatish mumkin.\n"
                 "5. Bunkerga 9 kishigacha bo'lsa 2 kishi, 10 va undan ko'p bo'lsa — yarmi kiradi. Shuncha o'yinchi qolganda o'yin tugaydi.",
        "no_url": "⚠️ WEBAPP_URL sozlanmagan. .env faylini tekshiring.",
        "no_room": "Bunday xona topilmadi yoki o'yin tugagan. Yangi xona oching 👇",
    },
    "ru": {
        "welcome": "☢️ Добро пожаловать в игру <b>Бункер</b>!\n\nМир охватила катастрофа. В бункере мест хватит не всем — "
                   "решайте голосованием, кто останется.\n\nСоздайте комнату и отправьте друзьям ссылку-приглашение.",
        "open": "🎮 Открыть игру",
        "join": "🚪 Войти в комнату {code}",
        "invited": "Вас пригласили в комнату <b>{code}</b>. Нажмите кнопку, чтобы войти 👇",
        "rules": "📜 <b>Правила</b>\n\n"
                 "1. Каждый игрок получает случайные карты: профессия, биология, здоровье, хобби, фобия, багаж, факт.\n"
                 "2. Каждый раунд все открывают по одной карте (в 1-м раунде — профессию).\n"
                 "3. После обсуждения голосование — игрок с большинством голосов выбывает.\n"
                 "4. При ничьей — переголосование между лидерами.\n"
                 "★ У каждого есть особая карта, её можно использовать один раз за игру.\n"
                 "5. В бункер попадают 2 игрока (до 9 игроков) или половина (10 и больше). Игра заканчивается, когда их остаётся столько.",
        "no_url": "⚠️ WEBAPP_URL не настроен. Проверьте файл .env.",
        "no_room": "Комната не найдена или игра закончилась. Создайте новую 👇",
    },
    "en": {
        "welcome": "☢️ Welcome to <b>Bunker</b>!\n\nThe world has ended. The bunker can't fit everyone — "
                   "vote to decide who stays.\n\nCreate a room and send your friends the invite link.",
        "open": "🎮 Open game",
        "join": "🚪 Join room {code}",
        "invited": "You've been invited to room <b>{code}</b>. Tap the button to join 👇",
        "rules": "📜 <b>Rules</b>\n\n"
                 "1. Each player gets random cards: profession, biology, health, hobby, phobia, baggage, fact.\n"
                 "2. Each round everyone reveals one card (profession in round 1).\n"
                 "3. After discussion, everyone votes — the player with most votes is out.\n"
                 "4. On a tie, the tied players face a re-vote.\n"
                 "★ Everyone has one special card, usable once per game.\n"
                 "5. 2 players get into the bunker (up to 9 players) or half (10 or more). The game ends when that many are left.",
        "no_url": "⚠️ WEBAPP_URL is not set. Check your .env file.",
        "no_room": "Room not found or the game is over. Create a new one 👇",
    },
}


def t(message: Message, key: str, **kw) -> str:
    # Telegram tili rus bo'lsa — ruscha, qolgan hamma holatda — o'zbekcha
    code = (message.from_user.language_code or "")[:2] if message.from_user else ""
    lang = "ru" if code == "ru" else "uz"
    return TEXTS[lang][key].format(**kw)


def room_exists(code: str) -> bool:
    from .hub import hub
    return code in hub.rooms


def webapp_button(text: str, room: str | None = None) -> InlineKeyboardMarkup:
    url = config.WEBAPP_URL + "/"
    if room:
        url += f"?room={room}"
    return InlineKeyboardMarkup(
        inline_keyboard=[[InlineKeyboardButton(text=text, web_app=WebAppInfo(url=url))]]
    )


@router.message(CommandStart())
async def cmd_start(message: Message, command: CommandObject):
    if not config.WEBAPP_URL:
        await message.answer(t(message, "no_url"))
        return
    code = (command.args or "").strip().upper()
    if code and room_exists(code):
        await message.answer(
            t(message, "invited", code=code),
            reply_markup=webapp_button(t(message, "join", code=code), room=code),
        )
        return
    if code:
        await message.answer(t(message, "no_room"), reply_markup=webapp_button(t(message, "open")))
        return
    await message.answer(t(message, "welcome"), reply_markup=webapp_button(t(message, "open")))


@router.message(Command("rules"))
async def cmd_rules(message: Message):
    await message.answer(t(message, "rules"))


@router.message(F.text)
async def any_text(message: Message):
    # Xona kodini to'g'ridan-to'g'ri yozsa ham kirish tugmasini beramiz
    code = message.text.strip().upper()
    if config.WEBAPP_URL and room_exists(code):
        await message.answer(
            t(message, "invited", code=code),
            reply_markup=webapp_button(t(message, "join", code=code), room=code),
        )
    else:
        await cmd_start(message, CommandObject(prefix="/", command="start", args=None))


async def setup_bot(bot: Bot):
    await bot.set_my_commands([
        BotCommand(command="start", description="Bunker 🎮"),
        BotCommand(command="rules", description="Qoidalar / Правила / Rules"),
    ])
    if config.WEBAPP_URL:
        await bot.set_chat_menu_button(
            menu_button=MenuButtonWebApp(text="Bunker", web_app=WebAppInfo(url=config.WEBAPP_URL + "/"))
        )


def create_dispatcher() -> Dispatcher:
    dp = Dispatcher()
    dp.include_router(router)
    return dp
