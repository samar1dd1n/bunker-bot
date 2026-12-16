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
    CallbackQuery,
    PreCheckoutQuery,
    WebAppInfo,
)

from . import analytics, config, payments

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
                 "5. Bunkerga 9 kishigacha bo'lsa 2 kishi, 10 va undan ko'p bo'lsa — yarmi kiradi. Shuncha o'yinchi qolganda o'yin tugaydi.\n\n"
                 "⭐ Xona ochish: {hours} soatga {price} ⭐ (birinchi xona bepul). Do'stlar bepul qo'shiladi.",
        "no_url": "⚠️ WEBAPP_URL sozlanmagan. .env faylini tekshiring.",
        "paid": "✅ To'lov qabul qilindi! Endi <b>{until}</b> gacha xohlagancha xona ochishingiz mumkin. Do'stlaringiz bepul qo'shiladi.",
        "pay_fail": "To'lov tekshiruvidan o'tmadi. Mini App'dan qaytadan urinib ko'ring.",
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
                 "5. В бункер попадают 2 игрока (до 9 игроков) или половина (10 и больше). Игра заканчивается, когда их остаётся столько.\n\n"
                 "⭐ Создание комнат: {price} ⭐ за {hours} ч (первая комната бесплатно). Друзья заходят бесплатно.",
        "no_url": "⚠️ WEBAPP_URL не настроен. Проверьте файл .env.",
        "paid": "✅ Оплата получена! До <b>{until}</b> можно создавать сколько угодно комнат. Друзья заходят бесплатно.",
        "pay_fail": "Платёж не прошёл проверку. Попробуйте ещё раз из Mini App.",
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
                 "5. 2 players get into the bunker (up to 9 players) or half (10 or more). The game ends when that many are left.\n\n"
                 "⭐ Creating rooms: {price} ⭐ for {hours}h (first room free). Friends join for free.",
        "no_url": "⚠️ WEBAPP_URL is not set. Check your .env file.",
        "paid": "✅ Payment received! You can create unlimited rooms until <b>{until}</b>. Friends join for free.",
        "pay_fail": "The payment didn't pass the check. Please try again from the Mini App.",
        "no_room": "Room not found or the game is over. Create a new one 👇",
    },
}


def t(message: Message, key: str, **kw) -> str:
    # Telegram tili rus bo'lsa — ruscha, qolgan hamma holatda — o'zbekcha
    code = (message.from_user.language_code or "")[:2] if message.from_user else ""
    lang = "ru" if code == "ru" else "uz"
    return TEXTS[lang][key].format(**kw)


def fmt_time(ts: float) -> str:
    # Toshkent vaqti (UTC+5)
    import datetime
    tz = datetime.timezone(datetime.timedelta(hours=5))
    return datetime.datetime.fromtimestamp(ts, tz).strftime("%d.%m %H:%M")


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
    analytics.track(message.from_user.id if message.from_user else None, "bot_start")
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
    text = t(message, "rules", hours=f"{config.PASS_HOURS:g}", price=config.PASS_PRICE_STARS)
    if not config.PAYMENTS_ENABLED:
        text = text.split("\n\n⭐")[0]
    elif not config.FREE_FIRST_ROOM:
        import re
        text = re.sub(r" \([^)]*\)\.", ".", text, count=0) if "⭐" in text else text
    await message.answer(text)


# ---------------- to'lov (Telegram Stars) ----------------
@router.pre_checkout_query()
async def pre_checkout(query: PreCheckoutQuery):
    ok = payments.check_payload(query.invoice_payload, query.from_user.id, query.total_amount, query.currency)
    if ok:
        await query.answer(ok=True)
    else:
        log.warning("noto'g'ri pre_checkout: %s %s", query.from_user.id, query.invoice_payload)
        await query.answer(ok=False, error_message="Invoice eskirgan. Mini App'dan qayta urinib ko'ring.")


@router.message(F.successful_payment)
async def on_paid(message: Message):
    sp = message.successful_payment
    uid = message.from_user.id
    until = payments.grant(uid, sp.telegram_payment_charge_id, sp.total_amount, sp.invoice_payload)
    analytics.track(uid, "paid")
    await message.answer(t(message, "paid", until=fmt_time(until)) +
                         f"\n\n<code>{sp.telegram_payment_charge_id}</code>")
    from .hub import hub
    await hub.send_access(uid)


# ---------------- to'lov bo'yicha yordam (bot ichida, avtomatik) ----------------
SUP = {
    "uz": {
        "menu": "💬 <b>To'lov bo'yicha yordam</b>\n\n{status}\n\nMuammongizni tanlang 👇",
        "st_active": "✅ Ruxsatingiz faol: <b>{until}</b> gacha.",
        "st_none": "Hozir faol ruxsatingiz yo'q.",
        "st_last": "Oxirgi to'lov: {stars} ⭐, {date}",
        "b_fix": "🚪 To'ladim, lekin xona ochilmayapti",
        "b_refund": "↩️ Pulimni qaytaring",
        "b_write": "✍️ Boshqa savol",
        "fixed": "✅ To'lovingiz topildi, ruxsat <b>{until}</b> gacha faol.\nMini App'ni yopib, qayta oching — \"Xona yaratish\" tugmasi pulsiz ishlaydi.",
        "not_found": "To'lovingiz hali kelmagan. Odatda bir necha soniyada keladi — 1 daqiqadan keyin yana tekshiring.\n\nStars yechilgan bo'lsa-yu, to'lov baribir chiqmasa, \"✍️ Boshqa savol\" orqali yozing.",
        "no_pay": "Sizda qaytariladigan to'lov yo'q.",
        "refunded": "✅ {stars} ⭐ Telegram hisobingizga qaytarildi.",
        "used": "Bu to'lovdan keyin {n} ta xona ochilgan, shuning uchun avtomatik qaytarib bo'lmaydi.\nSababini \"✍️ Boshqa savol\" orqali yozing — ko'rib chiqamiz.",
        "refund_off": "Qaytarish bo'yicha so'rovingizni \"✍️ Boshqa savol\" orqali yozing — ko'rib chiqamiz.",
        "refund_err": "Hozir qaytarib bo'lmadi. Birozdan keyin qayta urinib ko'ring.",
        "ask": "Muammoni <b>bitta xabarda</b> yozing (5 daqiqa ichida). Javob shu botga keladi.",
        "sent": "✅ Xabaringiz yuborildi. Javob shu botga keladi.",
        "too_often": "Siz yaqinda yozgansiz. Javobni kuting yoki {m} daqiqadan keyin yana yozing.",
        "no_admin": "Yordam hali sozlanmagan. Keyinroq urinib ko'ring.",
        "reply": "💬 <b>Admin javobi:</b>\n\n{text}",
    },
    "ru": {
        "menu": "💬 <b>Помощь с оплатой</b>\n\n{status}\n\nВыберите проблему 👇",
        "st_active": "✅ Доступ активен до <b>{until}</b>.",
        "st_none": "Сейчас у вас нет активного доступа.",
        "st_last": "Последний платёж: {stars} ⭐, {date}",
        "b_fix": "🚪 Оплатил, но комната не создаётся",
        "b_refund": "↩️ Верните деньги",
        "b_write": "✍️ Другой вопрос",
        "fixed": "✅ Платёж найден, доступ активен до <b>{until}</b>.\nЗакройте Mini App и откройте снова — «Создать комнату» сработает без оплаты.",
        "not_found": "Платёж ещё не пришёл. Обычно это занимает несколько секунд — проверьте через минуту.\n\nЕсли Stars списались, а платежа нет, напишите через «✍️ Другой вопрос».",
        "no_pay": "У вас нет платежей для возврата.",
        "refunded": "✅ {stars} ⭐ возвращены на ваш счёт Telegram.",
        "used": "После этого платежа создано комнат: {n}, поэтому автоматический возврат невозможен.\nОпишите причину через «✍️ Другой вопрос» — рассмотрим.",
        "refund_off": "Напишите запрос на возврат через «✍️ Другой вопрос» — рассмотрим.",
        "refund_err": "Сейчас вернуть не получилось. Попробуйте чуть позже.",
        "ask": "Опишите проблему <b>одним сообщением</b> (в течение 5 минут). Ответ придёт в этот бот.",
        "sent": "✅ Сообщение отправлено. Ответ придёт в этот бот.",
        "too_often": "Вы недавно писали. Дождитесь ответа или напишите через {m} мин.",
        "no_admin": "Поддержка пока не настроена. Попробуйте позже.",
        "reply": "💬 <b>Ответ админа:</b>\n\n{text}",
    },
}
TICKET_COOLDOWN = 10 * 60
_awaiting: dict[int, float] = {}   # kim hozir murojaat matnini yozmoqda
_last_ticket: dict[int, float] = {}


def lang_of(obj) -> str:
    code = (obj.from_user.language_code or "")[:2] if obj.from_user else ""
    return "ru" if code == "ru" else "uz"


def sup(obj, key: str, **kw) -> str:
    return SUP[lang_of(obj)][key].format(**kw)


def support_target() -> int | None:
    if config.SUPPORT_CHAT_ID:
        return config.SUPPORT_CHAT_ID
    return min(config.ADMIN_IDS) if config.ADMIN_IDS else None


@router.message(Command("paysupport"))
async def cmd_paysupport(message: Message):
    uid = message.from_user.id
    until = payments.pass_until(uid)
    import time as _t
    status = sup(message, "st_active", until=fmt_time(until)) if until > _t.time() else sup(message, "st_none")
    last = payments.last_payment(uid)
    if last:
        status += "\n" + sup(message, "st_last", stars=last[1], date=fmt_time(last[2]))
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text=sup(message, "b_fix"), callback_data="sup:fix")],
        [InlineKeyboardButton(text=sup(message, "b_refund"), callback_data="sup:refund")],
        [InlineKeyboardButton(text=sup(message, "b_write"), callback_data="sup:write")],
    ])
    await message.answer(sup(message, "menu", status=status), reply_markup=kb)


@router.callback_query(F.data == "sup:fix")
async def sup_fix(cb: CallbackQuery):
    await cb.answer()
    uid = cb.from_user.id
    import time as _t
    until = payments.pass_until(uid)
    if until > _t.time():
        from .hub import hub
        await hub.send_access(uid)   # Mini App ochiq bo'lsa — darhol yangilanadi
        await cb.message.answer(sup(cb, "fixed", until=fmt_time(until)))
    else:
        await cb.message.answer(sup(cb, "not_found"))


@router.callback_query(F.data == "sup:refund")
async def sup_refund(cb: CallbackQuery):
    await cb.answer()
    uid = cb.from_user.id
    last = payments.last_payment(uid)
    if not last:
        await cb.message.answer(sup(cb, "no_pay"))
        return
    if not config.AUTO_REFUND:
        await cb.message.answer(sup(cb, "refund_off"))
        return
    charge_id, stars, paid_at = last
    n = payments.created_since(uid, paid_at)
    if n:
        await cb.message.answer(sup(cb, "used", n=n))
        return
    try:
        await cb.bot.refund_star_payment(user_id=uid, telegram_payment_charge_id=charge_id)
    except Exception as e:
        log.warning("avto-qaytarish xatosi %s: %s", uid, e)
        await cb.message.answer(sup(cb, "refund_err"))
        return
    payments.mark_refunded(charge_id)
    log.info("avto-qaytarish: %s ⭐ user %s", stars, uid)
    await cb.message.answer(sup(cb, "refunded", stars=stars))
    from .hub import hub
    await hub.send_access(uid)


@router.callback_query(F.data == "sup:write")
async def sup_write(cb: CallbackQuery):
    await cb.answer()
    import time as _t
    uid = cb.from_user.id
    if not support_target():
        await cb.message.answer(sup(cb, "no_admin"))
        return
    left = TICKET_COOLDOWN - (_t.time() - _last_ticket.get(uid, 0))
    if left > 0:
        await cb.message.answer(sup(cb, "too_often", m=int(left // 60) + 1))
        return
    _awaiting[uid] = _t.time()
    await cb.message.answer(sup(cb, "ask"))


def _is_awaiting(message: Message) -> bool:
    import time as _t
    ts = _awaiting.get(message.from_user.id) if message.from_user else None
    return bool(ts and _t.time() - ts < 300)


@router.message(_is_awaiting, F.text, ~F.text.startswith("/"))
async def sup_ticket(message: Message):
    import time as _t
    uid = message.from_user.id
    _awaiting.pop(uid, None)
    _last_ticket[uid] = _t.time()
    target = support_target()
    u = message.from_user
    who = f"{u.full_name}" + (f" @{u.username}" if u.username else "")
    last = payments.last_payment(uid)
    pay = f"{last[1]} ⭐, {fmt_time(last[2])}\n<code>{last[0]}</code>" if last else "to'lov yo'q"
    until = payments.pass_until(uid)
    from html import escape
    text = (f"🎫 <b>Murojaat</b> — {escape(who)} (ID <code>{uid}</code>)\n"
            f"Oxirgi to'lov: {pay}\nRuxsat: {fmt_time(until) if until > _t.time() else 'yo‘q'}\n\n"
            f"{escape(message.text[:1500])}\n\n"
            f"↩️ Javob berish uchun shu xabarga <b>Reply</b> qiling.")
    try:
        sent = await message.bot.send_message(target, text)
    except Exception as e:
        log.warning("murojaatni yuborib bo'lmadi: %s", e)
        await message.answer(sup(message, "no_admin"))
        return
    payments.save_ticket(sent.chat.id, sent.message_id, uid)
    await message.answer(sup(message, "sent"))


def _is_ticket_reply(message: Message) -> bool:
    r = message.reply_to_message
    return bool(r and message.from_user and message.from_user.id in config.ADMIN_IDS
                and payments.ticket_user(message.chat.id, r.message_id))


@router.message(_is_ticket_reply, F.text)
async def sup_admin_reply(message: Message):
    from html import escape
    uid = payments.ticket_user(message.chat.id, message.reply_to_message.message_id)
    try:
        await message.bot.send_message(uid, f"💬 <b>Admin javobi / Ответ админа:</b>\n\n{escape(message.text)}")
        await message.reply("✅ Javob yuborildi")
    except Exception as e:
        await message.reply(f"Yuborib bo'lmadi: {e}")


@router.message(Command("stats"), F.from_user.id.in_(config.ADMIN_IDS or {0}))
async def cmd_stats(message: Message):
    from .hub import hub
    await message.answer(analytics.online_report(hub.online_snapshot()) + "\n\n" + analytics.format_report())


@router.message(Command("refund"), F.from_user.id.in_(config.ADMIN_IDS or {0}))
async def cmd_refund(message: Message, command: CommandObject):
    charge_id = (command.args or "").strip()
    row = payments.find_payment(charge_id) if charge_id else None
    if not row:
        await message.answer("Ishlatish: /refund TO'LOV_ID\nBunday to'lov topilmadi.")
        return
    uid, stars, _hours, refunded = row
    if refunded:
        await message.answer("Bu to'lov allaqachon qaytarilgan.")
        return
    try:
        await message.bot.refund_star_payment(user_id=uid, telegram_payment_charge_id=charge_id)
    except Exception as e:
        await message.answer(f"Qaytarib bo'lmadi: {e}")
        return
    payments.mark_refunded(charge_id)
    log.info("refund: %s ⭐ user %s ga qaytarildi", stars, uid)
    await message.answer(f"✅ {stars} ⭐ qaytarildi (user {uid}).")
    from .hub import hub
    await hub.send_access(uid)


@router.message(F.text, F.chat.type == "private")
async def any_text(message: Message):
    analytics.track(message.from_user.id if message.from_user else None, "bot_start")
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
        BotCommand(command="paysupport", description="To'lov bo'yicha yordam / Помощь с оплатой"),
    ])
    if config.WEBAPP_URL:
        await bot.set_chat_menu_button(
            menu_button=MenuButtonWebApp(text="Bunker", web_app=WebAppInfo(url=config.WEBAPP_URL + "/"))
        )


def create_dispatcher() -> Dispatcher:
    dp = Dispatcher()
    dp.include_router(router)
    return dp
