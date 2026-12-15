(() => {
  "use strict";

  // Telegram SDK (telegram.org) sekin yoki umuman yuklanmasa ham ilova ishlashi uchun:
  // initData'ni Telegram uzatgan URL hash'dan (#tgWebAppData=...) o'zimiz o'qiymiz.
  let tg = (window.Telegram && window.Telegram.WebApp) || null;
  const hashParams = new URLSearchParams(location.hash.slice(1));
  let INIT_DATA = (tg && tg.initData) || hashParams.get("tgWebAppData") || "";
  try {
    if (INIT_DATA) sessionStorage.setItem("bunker_init", INIT_DATA);
    else INIT_DATA = sessionStorage.getItem("bunker_init") || "";
  } catch (_) {}
  const initParams = new URLSearchParams(INIT_DATA);
  let tgUser = null;
  try { tgUser = JSON.parse(initParams.get("user") || "null"); } catch (_) {}
  const IN_TG = !!INIT_DATA;
  const params = new URLSearchParams(location.search);

  // ---------------- tarjimalar ----------------
  const I18N = {
    uz: {
      tagline: "Dunyoda falokat. Bunkerga hamma sig'maydi. Kim qolishini siz hal qilasiz.",
      create: "Xona yaratish", join: "Kirish", code_ph: "KOD", or_code: "yoki xona kodi bilan kiring",
      rules_title: "O'yin qoidalari",
      rules: [
        "Har bir o'yinchi tasodifiy kartalar oladi: kasb, biologiya, sog'liq, hobbi, fobiya, bagaj va fakt.",
        "Har raundda har kim bitta kartasini ochadi. 1-raundda hamma kasbini ochadi.",
        "Muhokama qiling: nega aynan siz bunkerga kerakligingizni isbotlang.",
        "Ovoz berish — eng ko'p ovoz olgan o'yinchi bunkerdan chiqariladi, uning hamma kartalari ochiladi.",
        "Durang bo'lsa — tenglashganlar orasida qayta ovoz beriladi.",
        "Har kimda bitta maxsus karta bor (Veto, Ayg'oqchi, Immunitet...). Uni o'yinda faqat bir marta ishlatish mumkin.",
        "Bunkerga 9 kishigacha bo'lsa 2 kishi, 10 va undan ko'p bo'lsa — yarmi kiradi. Shuncha o'yinchi qolganda o'yin tugaydi.",
      ],
      room: "Xona", invite: "Do'stlarni taklif qilish", copy: "Kodni nusxalash", copied: "Nusxalandi",
      players: "O'yinchilar", host: "boshlovchi", you: "siz", offline: "oflayn",
      start: "O'yinni boshlash", need_players: "Kamida {n} o'yinchi kerak ({c}/{n})",
      waiting_host: "Boshlovchi o'yinni boshlashini kuting…", leave: "Chiqish",
      leave_confirm: "Xonadan chiqasizmi?",
      round: "Raund", seats: "Joylar", alive: "O'yinda",
      catastrophe: "Falokat", bunker: "Bunker", stay: "Bunkerda qolish muddati", area: "Maydoni",
      my_cards: "Kartalarim", all_players: "O'yinchilar",
      reveal: "Ochish", opened: "ochilgan", hidden: "yopiq",
      reveal_hint_first: "1-raund: kasbingizni oching",
      reveal_hint: "Bu raundda bitta kartani oching",
      revealed_wait: "Kartangiz ochildi. Boshqalarni kuting…",
      you_out: "Siz bunkerdan chiqarildingiz. O'yinni kuzatishingiz mumkin.",
      start_vote: "Ovoz berishni boshlash", start_vote_wait: "Ovoz berishni boshlash ({a}/{b} ochdi)",
      vote_title: "Ovoz berish", revote_title: "Qayta ovoz berish (durang)",
      vote_hint: "Kim bunkerdan chiqib ketishi kerak?", voted: "ovoz berdi",
      votes_progress: "{a}/{b} ovoz berdi", end_vote: "Ovozni yakunlash",
      your_vote: "Ovozingiz qabul qilindi", wait_reveal: "O'yinchilar kartalarini ochmoqda",
      out: "chiqarildi", nothing_open: "Hali hech narsa ochilmagan", revealed_round: "ochdi ✓",
      eliminated_title: "Bunkerdan chiqarildi", random_pick: "Durang — qur'a bilan tanlandi",
      tie_title: "Durang!", tie_text: "Qayta ovoz berish: {names}",
      game_over: "O'yin tugadi", survivors: "Bunkerga kirganlar", eliminated_list: "Chiqarilganlar",
      play_again: "Yana o'ynash", ok: "Tushunarli", log: "Voqealar",
      open_in_tg: "O'yinni Telegram bot orqali oching.",
      reconnecting: "Qayta ulanmoqda…", connecting: "Bunkerga ulanmoqda…", conn_slow: "Ulanish sekin — qayta urinilmoqda ({n})…", reload: "Qayta yuklash", kicked_you: "Sizni xonadan chiqarishdi", pass_title: "Bunkerga ruxsatnoma", sp_title: "Maxsus karta", sp_use: "Ishlatish", sp_used: "Ishlatildi", sp_only_vote: "Faqat ovoz berish paytida ishlaydi", sp_pick: "Kimga ishlatasiz?", sp_pick_attr: "Qaysi kartani almashtirasiz?", sp_confirm: "\"{name}\" kartasini hozir ishlatasizmi? Uni faqat bir marta ishlatish mumkin.", sp_you: "o'zim", intel_title: "Ayg'oqchi xabari", intel_text: "{name}ning yopiq kartasi:", intel_only_you: "faqat siz bilasiz", veto_title: "Veto!", veto_text: "{name} ovoz berishni bekor qildi. Bu raundda hech kim chiqmaydi.", double_on: "Bu ovoz berishda sizning ovozingiz 2 ta hisoblanadi", immune: "immunitet", nick_label: "O'yindagi nikingiz", nick_ph: "Masalan: Samar", nick_first: "Xonaga kirish uchun avval nikingizni yozing", edit_nick: "Nikni o'zgartirish", save: "Saqlash", cancel: "Bekor qilish", votes_n: "{n} ta ovoz bilan", pass_sub: "Shu kodni do'stlaringizga yuboring", dispatch: "Favqulodda xabar", st_open: "Ochiq", st_secret: "Maxfiy", st_out: "Chiqarildi", st_safe: "Bunkerda", hidden_n: "{n} ta karta yopiq", vote_go_players: "Ovoz berish \"O'yinchilar\" bo'limida", chat: "Chat", chat_ph: "Xabar yozing…", chat_empty: "Hali xabar yo'q. Birinchi bo'lib yozing!", vote_btn: "Ovoz berish", my_choice: "Ovozingiz", vote_banner: "Kim bunkerdan chiqib ketishi kerak? Pastdagi o'yinchiga ovoz bering.",
      invite_text: "Bunker o'ynaymiz! Xona kodi: {code}",
      attrs: { profession: "Kasb", bio: "Biologiya", health: "Sog'liq", hobby: "Hobbi", phobia: "Fobiya", baggage: "Bagaj", fact: "Fakt" },
      ev: {
        renamed: "{old} endi {name}", special_used: "{name} maxsus kartani ishlatdi: {card}{target}", joined: "{name} qo'shildi", left: "{name} chiqib ketdi", kicked: "{name} chiqarib yuborildi",
        new_host: "{name} yangi boshlovchi", game_started: "O'yin boshlandi! Bunkerda {seats} ta joy bor",
        revealed: "{name} kartasini ochdi: {attr}", vote_started: "Ovoz berish boshlandi",
        tie: "Durang: {names}", eliminated: "{name} bunkerdan chiqarildi", finished: "O'yin tugadi",
      },
      err: {
        special_used: "Maxsus karta allaqachon ishlatilgan", special_phase: "Bu kartani hozir ishlatib bo'lmaydi", special_not_now: "Hozir immunitetni ishlatib bo'lmaydi", nothing_hidden: "Bu o'yinchining yopiq kartasi qolmagan", bad_target: "Bu o'yinchini tanlab bo'lmaydi", bad_card: "Noto'g'ri karta",
        name_taken: "Bu nik xonada band — boshqasini yozing", bad_name: "Nik 2 dan 20 tagacha belgi bo'lsin",
        room_not_found: "Bunday xona topilmadi", game_started: "O'yin allaqachon boshlangan",
        room_full: "Xona to'la", only_host: "Buni faqat boshlovchi qila oladi",
        not_enough_players: "O'yinchilar yetarli emas", already_revealed: "Bu raundda kartani ochib bo'ldingiz",
        profession_first: "1-raundda kasbni ochish kerak", self_vote: "O'zingizga ovoz bera olmaysiz",
        eliminated: "Siz o'yindan chiqqansiz", wrong_phase: "Hozir buni qilib bo'lmaydi",
        no_votes: "Hali hech kim ovoz bermadi", auth_failed: "Avtorizatsiya xatosi. Mini App'ni bot orqali qayta oching.",
        not_in_room: "Siz xonada emassiz", too_fast: "Juda tez yozyapsiz", empty_message: "Xabar bo'sh", default: "Xatolik yuz berdi",
      },
    },
    ru: {
      tagline: "Мир охватила катастрофа. В бункере мест хватит не всем. Решайте, кто останется.",
      create: "Создать комнату", join: "Войти", code_ph: "КОД", or_code: "или войдите по коду комнаты",
      rules_title: "Правила игры",
      rules: [
        "Каждый игрок получает случайные карты: профессия, биология, здоровье, хобби, фобия, багаж и факт.",
        "Каждый раунд все открывают по одной карте. В 1-м раунде — профессию.",
        "Обсуждайте: докажите, что именно вы нужны в бункере.",
        "Голосование — игрок с большинством голосов выбывает, все его карты открываются.",
        "При ничьей — переголосование между лидерами.",
        "У каждого есть одна особая карта (Вето, Шпион, Иммунитет...). Её можно использовать только один раз за игру.",
        "В бункер попадают 2 игрока (если игроков до 9) или половина (если 10 и больше). Игра заканчивается, когда их остаётся столько.",
      ],
      room: "Комната", invite: "Пригласить друзей", copy: "Скопировать код", copied: "Скопировано",
      players: "Игроки", host: "ведущий", you: "вы", offline: "офлайн",
      start: "Начать игру", need_players: "Нужно минимум {n} игроков ({c}/{n})",
      waiting_host: "Ждём, пока ведущий начнёт игру…", leave: "Выйти",
      leave_confirm: "Выйти из комнаты?",
      round: "Раунд", seats: "Мест", alive: "В игре",
      catastrophe: "Катастрофа", bunker: "Бункер", stay: "Срок пребывания", area: "Площадь",
      my_cards: "Мои карты", all_players: "Игроки",
      reveal: "Открыть", opened: "открыта", hidden: "скрыта",
      reveal_hint_first: "Раунд 1: откройте профессию",
      reveal_hint: "Откройте одну карту в этом раунде",
      revealed_wait: "Карта открыта. Ждём остальных…",
      you_out: "Вы выбыли из бункера. Можете наблюдать за игрой.",
      start_vote: "Начать голосование", start_vote_wait: "Начать голосование ({a}/{b} открыли)",
      vote_title: "Голосование", revote_title: "Переголосование (ничья)",
      vote_hint: "Кто должен покинуть бункер?", voted: "проголосовал",
      votes_progress: "Проголосовали {a}/{b}", end_vote: "Завершить голосование",
      your_vote: "Ваш голос принят", wait_reveal: "Игроки открывают карты",
      out: "выбыл", nothing_open: "Пока ничего не открыто", revealed_round: "открыл ✓",
      eliminated_title: "Покидает бункер", random_pick: "Ничья — выбран жребием",
      tie_title: "Ничья!", tie_text: "Переголосование: {names}",
      game_over: "Игра окончена", survivors: "Попали в бункер", eliminated_list: "Выбывшие",
      play_again: "Играть ещё", ok: "Понятно", log: "События",
      open_in_tg: "Откройте игру через Telegram-бота.",
      reconnecting: "Переподключение…", connecting: "Подключаемся к бункеру…", conn_slow: "Медленное соединение — пробуем снова ({n})…", reload: "Перезагрузить", kicked_you: "Вас исключили из комнаты", pass_title: "Пропуск в бункер", sp_title: "Особая карта", sp_use: "Использовать", sp_used: "Использована", sp_only_vote: "Работает только во время голосования", sp_pick: "На кого используете?", sp_pick_attr: "Какую карту обменять?", sp_confirm: "Использовать карту «{name}» сейчас? Это можно сделать только один раз.", sp_you: "себя", intel_title: "Донесение шпиона", intel_text: "Закрытая карта игрока {name}:", intel_only_you: "знаете только вы", veto_title: "Вето!", veto_text: "{name} отменил голосование. В этом раунде никто не выбывает.", double_on: "В этом голосовании ваш голос считается за два", immune: "иммунитет", nick_label: "Ваш ник в игре", nick_ph: "Например: Samar", nick_first: "Чтобы войти в комнату, сначала введите ник", edit_nick: "Изменить ник", save: "Сохранить", cancel: "Отмена", votes_n: "Голосов против: {n}", pass_sub: "Отправьте этот код друзьям", dispatch: "Экстренное сообщение", st_open: "Открыто", st_secret: "Секретно", st_out: "Выбыл", st_safe: "В бункере", hidden_n: "Закрытых карт: {n}", vote_go_players: "Голосование — во вкладке «Игроки»", chat: "Чат", chat_ph: "Написать сообщение…", chat_empty: "Сообщений пока нет. Напишите первым!", vote_btn: "Голосовать", my_choice: "Ваш голос", vote_banner: "Кто должен покинуть бункер? Проголосуйте за игрока ниже.",
      invite_text: "Играем в Бункер! Код комнаты: {code}",
      attrs: { profession: "Профессия", bio: "Биология", health: "Здоровье", hobby: "Хобби", phobia: "Фобия", baggage: "Багаж", fact: "Факт" },
      ev: {
        renamed: "{old} теперь {name}", special_used: "{name} использовал особую карту: {card}{target}", joined: "{name} присоединился", left: "{name} вышел", kicked: "{name} исключён",
        new_host: "{name} — новый ведущий", game_started: "Игра началась! Мест в бункере: {seats}",
        revealed: "{name} открыл карту: {attr}", vote_started: "Началось голосование",
        tie: "Ничья: {names}", eliminated: "{name} покидает бункер", finished: "Игра окончена",
      },
      err: {
        special_used: "Особая карта уже использована", special_phase: "Эту карту сейчас нельзя использовать", special_not_now: "Сейчас иммунитет использовать нельзя", nothing_hidden: "У этого игрока не осталось закрытых карт", bad_target: "Этого игрока нельзя выбрать", bad_card: "Неверная карта",
        name_taken: "Этот ник уже занят — выберите другой", bad_name: "Ник должен быть от 2 до 20 символов",
        room_not_found: "Комната не найдена", game_started: "Игра уже началась",
        room_full: "Комната заполнена", only_host: "Это может сделать только ведущий",
        not_enough_players: "Недостаточно игроков", already_revealed: "Вы уже открыли карту в этом раунде",
        profession_first: "В 1-м раунде нужно открыть профессию", self_vote: "Нельзя голосовать за себя",
        eliminated: "Вы выбыли из игры", wrong_phase: "Сейчас это сделать нельзя",
        no_votes: "Ещё никто не проголосовал", auth_failed: "Ошибка авторизации. Откройте Mini App заново через бота.",
        not_in_room: "Вы не в комнате", too_fast: "Слишком быстро", empty_message: "Пустое сообщение", default: "Произошла ошибка",
      },
    },
    en: {
      tagline: "The world has ended. The bunker can't fit everyone. You decide who stays.",
      create: "Create room", join: "Join", code_ph: "CODE", or_code: "or join with a room code",
      rules_title: "How to play",
      rules: [
        "Every player gets random cards: profession, biology, health, hobby, phobia, baggage and a fact.",
        "Each round everyone reveals one card. In round 1 everyone reveals their profession.",
        "Discuss: prove why the bunker needs you.",
        "Vote — the player with the most votes is kicked out and all their cards are revealed.",
        "On a tie, the tied players face a re-vote.",
        "Everyone has one special card (Veto, Spy, Immunity...). It can be used only once per game.",
        "2 players get into the bunker (up to 9 players) or half (10 or more). The game ends when that many are left.",
      ],
      room: "Room", invite: "Invite friends", copy: "Copy code", copied: "Copied",
      players: "Players", host: "host", you: "you", offline: "offline",
      start: "Start game", need_players: "At least {n} players needed ({c}/{n})",
      waiting_host: "Waiting for the host to start…", leave: "Leave",
      leave_confirm: "Leave the room?",
      round: "Round", seats: "Seats", alive: "Alive",
      catastrophe: "Catastrophe", bunker: "Bunker", stay: "Time in bunker", area: "Area",
      my_cards: "My cards", all_players: "Players",
      reveal: "Reveal", opened: "revealed", hidden: "hidden",
      reveal_hint_first: "Round 1: reveal your profession",
      reveal_hint: "Reveal one card this round",
      revealed_wait: "Card revealed. Waiting for others…",
      you_out: "You were kicked out of the bunker. You can keep watching.",
      start_vote: "Start voting", start_vote_wait: "Start voting ({a}/{b} revealed)",
      vote_title: "Voting", revote_title: "Re-vote (tie)",
      vote_hint: "Who should leave the bunker?", voted: "voted",
      votes_progress: "{a}/{b} voted", end_vote: "End voting",
      your_vote: "Your vote is in", wait_reveal: "Players are revealing cards",
      out: "out", nothing_open: "Nothing revealed yet", revealed_round: "revealed ✓",
      eliminated_title: "Leaves the bunker", random_pick: "Tie — chosen by lot",
      tie_title: "Tie!", tie_text: "Re-vote between: {names}",
      game_over: "Game over", survivors: "Made it into the bunker", eliminated_list: "Kicked out",
      play_again: "Play again", ok: "Got it", log: "Events",
      open_in_tg: "Open the game through the Telegram bot.",
      reconnecting: "Reconnecting…", connecting: "Connecting to the bunker…", conn_slow: "Slow connection — retrying ({n})…", reload: "Reload", kicked_you: "You were removed from the room", pass_title: "Bunker pass", sp_title: "Special card", sp_use: "Use", sp_used: "Used", sp_only_vote: "Works only during voting", sp_pick: "Use it on whom?", sp_pick_attr: "Which card to swap?", sp_confirm: "Use \"{name}\" now? You can use it only once.", sp_you: "myself", intel_title: "Spy report", intel_text: "{name}'s hidden card:", intel_only_you: "only you know", veto_title: "Veto!", veto_text: "{name} cancelled the vote. Nobody leaves this round.", double_on: "Your vote counts twice in this vote", immune: "immunity", nick_label: "Your nickname", nick_ph: "e.g. Samar", nick_first: "Enter a nickname to join the room", edit_nick: "Change nickname", save: "Save", cancel: "Cancel", votes_n: "{n} votes against", pass_sub: "Send this code to your friends", dispatch: "Emergency broadcast", st_open: "Revealed", st_secret: "Classified", st_out: "Kicked out", st_safe: "Safe inside", hidden_n: "{n} cards hidden", vote_go_players: "Voting is in the Players tab", chat: "Chat", chat_ph: "Write a message…", chat_empty: "No messages yet. Say something!", vote_btn: "Vote", my_choice: "Your vote", vote_banner: "Who should leave the bunker? Vote for a player below.",
      invite_text: "Let's play Bunker! Room code: {code}",
      attrs: { profession: "Profession", bio: "Biology", health: "Health", hobby: "Hobby", phobia: "Phobia", baggage: "Baggage", fact: "Fact" },
      ev: {
        renamed: "{old} is now {name}", special_used: "{name} used a special card: {card}{target}", joined: "{name} joined", left: "{name} left", kicked: "{name} was removed",
        new_host: "{name} is the new host", game_started: "Game started! The bunker has {seats} seats",
        revealed: "{name} revealed: {attr}", vote_started: "Voting started",
        tie: "Tie: {names}", eliminated: "{name} leaves the bunker", finished: "Game over",
      },
      err: {
        special_used: "Special card already used", special_phase: "This card can't be used right now", special_not_now: "Immunity can't be used right now", nothing_hidden: "This player has no hidden cards left", bad_target: "You can't pick this player", bad_card: "Wrong card",
        name_taken: "That nickname is taken — pick another", bad_name: "Nickname must be 2–20 characters",
        room_not_found: "Room not found", game_started: "The game has already started",
        room_full: "The room is full", only_host: "Only the host can do this",
        not_enough_players: "Not enough players", already_revealed: "You already revealed a card this round",
        profession_first: "Reveal your profession in round 1", self_vote: "You can't vote for yourself",
        eliminated: "You are out of the game", wrong_phase: "You can't do that right now",
        no_votes: "Nobody has voted yet", auth_failed: "Auth error. Reopen the Mini App from the bot.",
        not_in_room: "You are not in a room", too_fast: "Slow down a bit", empty_message: "Empty message", default: "Something went wrong",
      },
    },
  };

  const ATTRS = ["profession", "bio", "health", "hobby", "phobia", "baggage", "fact"];
  const ICONS = { profession: "💼", bio: "🧬", health: "❤️", hobby: "🎯", phobia: "😱", baggage: "🎒", fact: "💡" };

  // ---------------- holat ----------------
  const tgLang = tgUser && tgUser.language_code;
  let lang = localStorage.getItem("bunker_lang") || ((tgLang || "").slice(0, 2) === "ru" ? "ru" : "uz");
  if (!I18N[lang]) lang = "uz";

  let ws = null;
  let S = null;            // serverdan kelgan holat
  let gotFirstState = false;
  let tab = "cards";
  let botUsername = null;
  let retry = 0;
  let lastResultKey = null;
  let freshConnect = true;   // ulangandan keyingi birinchi holat
  let pendingRoom =
    initParams.get("start_param") || params.get("room") || null;
  if (pendingRoom) pendingRoom = pendingRoom.toUpperCase();

  const app = document.getElementById("app");
  const chatBox = document.getElementById("chatbox");
  const chatList = document.getElementById("chat-list");
  const dock = document.getElementById("dock");
  const dockActions = document.getElementById("dock-actions");
  const chatForm = document.getElementById("chat-form");
  const chatInput = document.getElementById("chat-input");
  let chatMsgs = [];
  let nick = "";
  try { nick = localStorage.getItem("bunker_nick") || ""; } catch (_) {}
  const cleanNick = (v) => String(v || "").replace(/\s+/g, " ").trim().slice(0, 20);
  function readNick() {
    const el = document.getElementById("nick");
    const v = cleanNick(el ? el.value : nick);
    if (v.length < 2) {
      toast(T("nick_first")); notify("error");
      if (el) el.focus();
      return null;
    }
    nick = v;
    try { localStorage.setItem("bunker_nick", v); } catch (_) {}
    return v;
  }
  let lastChatText = "";
  const toastEl = document.getElementById("toast");
  const modalEl = document.getElementById("modal");

  // ---------------- yordamchilar ----------------
  const T = (key, vars) => {
    let s = I18N[lang][key] ?? I18N.uz[key] ?? key;
    if (vars) for (const [k, v] of Object.entries(vars)) s = s.split(`{${k}}`).join(v);
    return s;
  };
  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) =>
    ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const initials = (name) => esc((name || "?").trim().split(/\s+/).map((w) => w[0]).slice(0, 2).join("").toUpperCase());
  const haptic = (type = "light") => {
    try { tg && tg.HapticFeedback && tg.HapticFeedback.impactOccurred(type); } catch (_) {}
  };
  const notify = (type) => {
    try { tg && tg.HapticFeedback && tg.HapticFeedback.notificationOccurred(type); } catch (_) {}
  };

  let toastTimer = null;
  function toast(msg) {
    toastEl.textContent = msg;
    toastEl.classList.remove("hidden");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => toastEl.classList.add("hidden"), 2600);
  }

  function modal(html) {
    modalEl.innerHTML = `<div class="box">${html}<div style="height:14px"></div>
      <button class="btn primary" data-act="close-modal">${T("ok")}</button></div>`;
    modalEl.classList.remove("hidden");
  }

  function confirmBox(text, cb) {
    if (tg && tg.showConfirm && IN_TG) tg.showConfirm(text, (ok) => ok && cb());
    else if (window.confirm(text)) cb();
  }

  function send(obj) {
    if (ws && ws.readyState === 1) ws.send(JSON.stringify(obj));
  }

  function playerName(id) {
    const p = S && S.players.find((x) => x.id === id);
    return p ? p.name : "?";
  }

  function evText(e) {
    const tpl = I18N[lang].ev[e.key];
    if (!tpl) return "";
    const vars = { ...e };
    if (e.attr) vars.attr = I18N[lang].attrs[e.attr] || e.attr;
    if (e.names) vars.names = e.names.join(", ");
    if (e.key === "special_used") {
      vars.card = (S && S.special_names && S.special_names[e.card]) || e.card;
      vars.target = e.target ? ` → ${e.target}` : "";
    }
    let s = tpl;
    for (const [k, v] of Object.entries(vars)) s = s.split(`{${k}}`).join(esc(v));
    return s;
  }

  // ---------------- ulanish ----------------
  let connectTimer = null;
  let attempts = 0;
  let logged = 0;
  function clog(msg) {
    // Telefondagi muammolarni Mac/server terminaliga yuborish (sessiyada ko'pi bilan 15 ta)
    if (logged++ > 15) return;
    const body = JSON.stringify({ m: String(msg).slice(0, 300), a: attempts });
    try {
      if (!(navigator.sendBeacon && navigator.sendBeacon("/api/clientlog", body)))
        fetch("/api/clientlog", { method: "POST", body, keepalive: true }).catch(() => {});
    } catch (_) {}
  }
  window.addEventListener("error", (e) => clog(`js error: ${e.message} @${e.lineno}`));

  function renderConnecting() {
    if (gotFirstState) return;
    setDock("");
    const slow = attempts > 1;
    app.innerHTML = `<div class="screen center">${topbar()}
      <div class="hero">${VAULT_SVG}<h1 class="title">Bunker</h1>
      <p class="tagline">${slow ? T("conn_slow", { n: attempts }) : T("connecting")}</p>
      ${slow ? `<button class="btn steel" style="max-width:260px;margin:14px auto 0" data-act="reload">${T("reload")}</button>` : ""}
      </div></div>`;
  }

  function connect() {
    const proto = location.protocol === "https:" ? "wss" : "ws";
    attempts++;
    const started = Date.now();
    try {
      ws = new WebSocket(`${proto}://${location.host}/ws`);
    } catch (e) {
      clog(`ws create failed: ${e}`);
      setTimeout(connect, 1500);
      return;
    }
    const thisWs = ws;
    clearTimeout(connectTimer);
    connectTimer = setTimeout(() => {
      if (thisWs.readyState !== 1) {
        clog(`ws timeout 8s (state ${thisWs.readyState})`);
        try { thisWs.close(); } catch (_) {}
      }
    }, 8000);

    ws.onopen = () => {
      clearTimeout(connectTimer);
      if (attempts > 1 || Date.now() - started > 3000) clog(`ws opened after ${Date.now() - started}ms`);
      retry = 0;
      freshConnect = true;
      const auth = { type: "auth", lang };
      if (INIT_DATA) auth.init_data = INIT_DATA;
      else if (params.get("dev_user")) {
        auth.dev_user = params.get("dev_user");
        auth.dev_name = params.get("dev_name") || `Test ${params.get("dev_user")}`;
      }
      ws.send(JSON.stringify(auth));
      ws.send(JSON.stringify({ type: "lang", lang }));
    };

    ws.onmessage = (ev) => {
      const msg = JSON.parse(ev.data);
      if (msg.type === "state") onState(msg.data);
      else if (msg.type === "error") {
        notify("error");
        toast(I18N[lang].err[msg.code] || I18N[lang].err.default);
        if (msg.code === "too_fast" && !chatInput.value) chatInput.value = lastChatText;
        if (msg.code === "room_not_found") { pendingRoom = null; render(); }
        if (msg.code === "name_taken" || msg.code === "bad_name") {
          const el = document.getElementById("nick") || document.getElementById("nick-edit");
          if (el) el.focus();
        }
      } else if (msg.type === "chat") {
        onChat(msg.msg);
      } else if (msg.type === "kicked") {
        toast(T("kicked_you"));
      }
    };

    ws.onclose = (ev) => {
      clearTimeout(connectTimer);
      if (ev.code === 4001) { clog("auth failed (4001)"); renderNoAuth(); return; }
      if (ev.code === 4000) return; // boshqa oynada ochildi
      if (!gotFirstState) { clog(`ws closed before state: code ${ev.code}`); renderConnecting(); }
      if (gotFirstState) toast(T("reconnecting"));
      retry = Math.min(retry + 1, 6);
      setTimeout(connect, 600 * retry);
    };
  }

  function onState(data) {
    const prev = S;
    S = data;
    if (!gotFirstState) {
      gotFirstState = true;
      if (pendingRoom && S && S.code === pendingRoom) pendingRoom = null;
      else if (pendingRoom && (cleanNick(nick).length >= 2 || S)) {
        const meNow = S && S.players.find((p) => p.id === S.me);
        send({ type: "join", code: pendingRoom, name: cleanNick(nick).length >= 2 ? cleanNick(nick) : cleanNick(meNow && meNow.name) });
        pendingRoom = null;
      }
      // nik hali yo'q bo'lsa — pendingRoom saqlanadi, bosh ekranda kod tayyor turadi
    }
    if (S) pendingRoom = null;
    if (S && prev && prev.phase !== S.phase && S.phase === "reveal" && S.round === 1) tab = "cards";
    if (S && S.phase === "vote" && (!prev || prev.phase !== "vote")) tab = "players";
    if (S && prev && prev.my_revealed && S.my_revealed && prev.code === S.code)
      freshAttrs = S.my_revealed.filter((a) => !prev.my_revealed.includes(a));
    if (S && S.chat) setChat(S.chat);
    if (!S) setChat([]);
    checkResultPopup();
    checkIntelPopup();
    freshConnect = false;
    try {
      if (tg && IN_TG) {
        if (S && (S.phase === "reveal" || S.phase === "vote")) tg.enableClosingConfirmation();
        else tg.disableClosingConfirmation();
      }
    } catch (_) {}
    render();
  }

  function checkResultPopup() {
    if (!S || !S.last_result) return;
    const r = S.last_result;
    const key = `${S.code}:${r.id}`;
    if (key === lastResultKey) return;
    lastResultKey = key;
    if (freshConnect) return; // qayta ulanganda eski natijani ko'rsatmaymiz
    if (r.eliminated) {
      const isMe = r.eliminated === S.me;
      notify(isMe ? "error" : "warning");
      const votes = r.counts[r.eliminated] || 0;
      modal(`<div class="photo lg">${initials(playerName(r.eliminated))}</div>
        <h2>${esc(playerName(r.eliminated))}</h2>
        <div class="stamp big out drop">${T("st_out")}</div>
        <p class="m-note">${T("votes_n", { n: votes })}${r.random ? `<br>${T("random_pick")}` : ""}</p>`);
    } else if (r.veto) {
      notify("warning");
      modal(`<div class="m-scale">✋</div><h2>${T("veto_title")}</h2>
        <div class="m-note">${T("veto_text", { name: esc(playerName(r.veto)) })}</div>`);
    } else if (r.tie) {
      notify("warning");
      modal(`<div class="m-scale">⚖</div><h2>${T("tie_title")}</h2>
        <div class="m-note">${T("tie_text", { names: r.tie.map((id) => esc(playerName(id))).join(", ") })}</div>`);
    }
  }

  let intelSeen = null;
  function checkIntelPopup() {
    const list = (S && S.my_intel) || [];
    if (intelSeen === null || freshConnect || list.length < intelSeen) { intelSeen = list.length; return; }
    if (list.length > intelSeen) {
      const i = list[list.length - 1];
      notify("success");
      modal(`<div class="m-scale">🕵</div><h2>${T("intel_title")}</h2>
        <div class="m-note">${T("intel_text", { name: esc(playerName(i.target)) })}</div>
        <div class="strip ${CAT[i.attr]}" style="margin-top:10px;text-align:left"><span class="s-cat">${I18N[lang].attrs[i.attr]}</span><span class="s-val">${esc(i.value)}</span></div>`);
    }
    intelSeen = list.length;
  }

  // ---------------- maxsus karta ----------------
  function specialUsable() {
    const sp = S && S.my_special;
    return !!(sp && !sp.used && S.my_alive && sp.phases.includes(S.phase));
  }

  function specialBlock() {
    const sp = S.my_special;
    if (!sp) return "";
    const usable = specialUsable();
    let note = "";
    if (!sp.used && S.my_alive && !sp.phases.includes(S.phase) && sp.phases.length === 1) note = T("sp_only_vote");
    return `<div class="spcard ${sp.used ? "used" : ""}">
      <div class="sp-band">★ ${T("sp_title")}</div>
      <div class="sp-name">${esc(sp.name)}</div>
      <div class="sp-desc">${esc(sp.desc)}</div>
      ${note ? `<div class="sp-note">${note}</div>` : ""}
      ${usable ? `<button class="btn primary sp-btn" data-act="use-special">${T("sp_use")}</button>` : ""}
      ${sp.used ? `<div class="stamp open">${T("sp_used")}</div>` : ""}
    </div>`;
  }

  let spTarget = null;
  function openSpecialPicker() {
    const sp = S.my_special;
    if (!specialUsable()) return;
    if (!sp.target) {
      confirmBox(T("sp_confirm", { name: sp.name }), () => send({ type: "special" }));
      return;
    }
    const list = S.players.filter((p) => p.alive && (sp.target === "any" || p.id !== S.me));
    modalEl.innerHTML = `<div class="box">
      <h2>${esc(sp.name)}</h2><p class="m-note">${T("sp_pick")}</p>
      <div class="pick-list">${list.map((p) => `<button class="pick" data-act="special-target" data-id="${p.id}">
        ${photo(p.name)}<span>${esc(p.name)}${p.id === S.me ? ` (${T("sp_you")})` : ""}</span></button>`).join("")}</div>
      <button class="btn ink sm" style="margin-top:12px" data-act="close-modal">${T("cancel")}</button></div>`;
    modalEl.classList.remove("hidden");
  }

  function pickSpecialAttr(targetId) {
    spTarget = targetId;
    modalEl.innerHTML = `<div class="box">
      <h2>${esc(S.my_special.name)}</h2><p class="m-note">${T("sp_pick_attr")}</p>
      <div class="m-actions" style="margin-top:12px">
        <button class="btn steel sm" data-act="special-attr" data-attr="health">${I18N[lang].attrs.health}</button>
        <button class="btn steel sm" data-act="special-attr" data-attr="baggage">${I18N[lang].attrs.baggage}</button>
      </div>
      <button class="btn ink sm" style="margin-top:10px" data-act="close-modal">${T("cancel")}</button></div>`;
  }

  // ---------------- chat ----------------
  function nearBottom() {
    return window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 160;
  }

  function chatHtml(m) {
    const mine = S && m.uid === S.me;
    const p = S && S.players.find((x) => x.id === m.uid);
    const out = p && !p.alive;
    const time = new Date(m.ts * 1000).toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" });
    return `<div class="msg ${mine ? "mine" : ""} ${out ? "out" : ""}">
      ${mine ? "" : `<div class="msg-name">${esc(m.name)}${out ? " 🚪" : ""}</div>`}
      <div class="msg-text">${esc(m.text)}</div><div class="msg-time">${time}</div></div>`;
  }

  function renderChat(scroll) {
    if (!S) return;
    chatList.innerHTML = chatMsgs.length
      ? chatMsgs.map(chatHtml).join("")
      : `<div class="empty" style="text-align:center;padding:8px">${T("chat_empty")}</div>`;
    document.getElementById("chat-title").textContent = T("chat");
    chatInput.placeholder = T("chat_ph");
    if (scroll) chatList.scrollTop = chatList.scrollHeight;
  }

  function chatAtBottom() {
    return chatList.scrollHeight - chatList.scrollTop - chatList.clientHeight < 40;
  }

  function setChat(list) {
    const changed = list.length !== chatMsgs.length ||
      (list.length && chatMsgs.length && list[list.length - 1].id !== chatMsgs[chatMsgs.length - 1].id);
    chatMsgs = list.slice();
    if (changed) renderChat(true);
  }

  function onChat(m) {
    if (chatMsgs.some((x) => x.id === m.id)) return;
    const stick = chatAtBottom();          // foydalanuvchi eski xabarlarni o'qiyotgan bo'lsa — joyidan siljitmaymiz
    chatMsgs.push(m);
    if (chatMsgs.length > 100) chatMsgs.shift();
    const mine = S && m.uid === S.me;
    renderChat(stick || mine);
    if (!mine) {
      haptic("soft");
      if (!nearBottom()) toast(`💬 ${m.name}: ${m.text.slice(0, 60)}`);
    }
  }

  function setDock(html) {
    dockActions.innerHTML = html;
    const inRoom = !!S;
    dock.classList.toggle("hidden", !inRoom);
    chatBox.classList.toggle("hidden", !inRoom);
    document.body.classList.toggle("in-room", inRoom);
    if (inRoom) { const st = chatAtBottom(); renderChat(st); }
  }

  chatForm.addEventListener("submit", (e) => {
    e.preventDefault();
    const text = chatInput.value.trim();
    if (!text) return;
    lastChatText = text;
    send({ type: "chat", text });
    chatInput.value = "";
  });

  // ---------------- chizish ----------------
  const CAT = { profession: "c-prof", bio: "c-bio", health: "c-health", hobby: "c-hobby", phobia: "c-phobia", baggage: "c-bag", fact: "c-fact" };
  let freshAttrs = [];       // shu holatda yangi ochilgan o'z kartalarim (ag'darilish animatsiyasi uchun)

  const VAULT_SVG = `<svg class="vault" viewBox="0 0 200 200" aria-hidden="true">
    <defs>
      <radialGradient id="vg" cx="45%" cy="40%" r="65%"><stop offset="0" stop-color="#7d8577"/><stop offset="1" stop-color="#3b4038"/></radialGradient>
      <pattern id="hz" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
        <rect width="14" height="14" fill="#d9a330"/><rect width="7" height="14" fill="#23271f"/></pattern>
    </defs>
    <circle cx="100" cy="100" r="98" fill="url(#hz)"/>
    <circle cx="100" cy="100" r="84" fill="#2a2e27"/>
    <circle cx="100" cy="100" r="78" fill="url(#vg)" stroke="#20241d" stroke-width="3"/>
    ${Array.from({ length: 12 }, (_, i) => {
      const a = (i / 12) * Math.PI * 2, x = 100 + Math.cos(a) * 68, y = 100 + Math.sin(a) * 68;
      return `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="3.4" fill="#2a2e27"/><circle cx="${(x - 0.8).toFixed(1)}" cy="${(y - 0.8).toFixed(1)}" r="1.4" fill="#9aa292"/>`;
    }).join("")}
    <g class="wheel">
      <circle cx="100" cy="100" r="40" fill="none" stroke="#1f231c" stroke-width="9"/>
      <circle cx="100" cy="100" r="40" fill="none" stroke="#8b9385" stroke-width="5"/>
      ${[0, 60, 120].map((d) => `<rect x="96" y="58" width="8" height="84" rx="3" fill="#8b9385" stroke="#1f231c" stroke-width="2" transform="rotate(${d} 100 100)"/>`).join("")}
      <circle cx="100" cy="100" r="13" fill="#5e665a" stroke="#1f231c" stroke-width="3"/>
    </g>
  </svg>`;

  function topbar() {
    return `<div class="topbar">
      <div class="brand"><span class="brand-mark"></span>Bunker</div>
      <div class="top-right">
        <div class="lang-switch">
          ${["uz", "ru", "en"].map((l) => `<button data-act="lang" data-lang="${l}" class="${l === lang ? "on" : ""}">${l.toUpperCase()}</button>`).join("")}
        </div>
        ${S ? `<button class="icon-btn" data-act="leave" aria-label="${T("leave")}" title="${T("leave")}">⏏</button>` : ""}
      </div>
    </div>`;
  }

  function render() {
    if (!gotFirstState) return;
    if (!S) return renderHome();
    if (S.phase === "lobby") return renderLobby();
    if (S.phase === "finished") return renderFinished();
    return renderGame();
  }

  function renderNoAuth() {
    setDock("");
    app.innerHTML = `<div class="screen center">${topbar()}
      <div class="hero">${VAULT_SVG}<h1 class="title">Bunker</h1>
      <p class="tagline">${T("open_in_tg")}</p></div></div>`;
  }

  function renderHome() {
    const typed = (document.getElementById("code") || {}).value || pendingRoom || "";
    const typedNick = (document.getElementById("nick") || {}).value ?? nick;
    setDock("");
    app.innerHTML = `<div class="screen">
      ${topbar()}
      <div class="hero">${VAULT_SVG}<h1 class="title">Bunker</h1><p class="tagline">${T("tagline")}</p></div>
      <div class="stack">
        ${pendingRoom ? `<div class="invite-note">${T("nick_first")}</div>` : ""}
        <label class="nick-field">
          <span>${T("nick_label")}</span>
          <input id="nick" maxlength="20" placeholder="${T("nick_ph")}" value="${esc(typedNick)}" autocomplete="nickname" enterkeyhint="done">
        </label>
        ${pendingRoom ? "" : `<button class="btn primary big" data-act="create">${T("create")}</button>`}
        <div class="join-row">
          <input id="code" class="code-input" maxlength="6" placeholder="${T("code_ph")}" value="${esc(typed)}" autocomplete="off" aria-label="${T("code_ph")}">
          <button class="btn ${pendingRoom ? "primary" : "steel"}" data-act="join">${T("join")}</button>
        </div>
      </div>
      <details class="manual"><summary>${T("rules_title")}</summary>
        <ol>${I18N[lang].rules.map((r) => `<li>${r}</li>`).join("")}</ol>
      </details>
    </div>`;
  }

  function photo(name) {
    return `<div class="photo">${initials(name)}</div>`;
  }

  function renderLobby() {
    const isHost = S.host_id === S.me;
    const count = S.players.length;
    const enough = count >= S.min_players;
    app.innerHTML = `<div class="screen">
      ${topbar()}
      <div class="pass">
        <div class="pass-head">${T("pass_title")}</div>
        <div class="pass-code">${esc(S.code)}</div>
        <div class="pass-sub">${T("pass_sub")}</div>
        <div class="pass-actions">
          <button class="btn ink sm" data-act="copy">${T("copy")}</button>
          <button class="btn ink sm" data-act="invite">${T("invite")}</button>
        </div>
      </div>
      <div class="roster">
        <div class="roster-head"><span>${T("players")}</span><span>${count} / ${S.max_players}</span></div>
        ${S.players.map((p) => `<div class="roster-row">
            ${photo(p.name)}
            <div class="r-name">${esc(p.name)}</div>
            ${p.id === S.me ? `<button class="edit-btn" data-act="edit-nick" aria-label="${T("edit_nick")}" title="${T("edit_nick")}">✎</button>` : ""}
            ${p.is_host ? `<span class="tag host">${T("host")}</span>` : ""}
            ${p.id === S.me ? `<span class="tag">${T("you")}</span>` : ""}
            ${!p.online ? `<span class="tag off">${T("offline")}</span>` : ""}
            ${isHost && p.id !== S.me ? `<button class="x-btn" data-act="kick" data-id="${p.id}" aria-label="kick">✕</button>` : ""}
          </div>`).join("")}
      </div>
      ${logBlock()}
    </div>`;
    setDock(isHost
      ? `<button class="btn primary" data-act="start" ${enough ? "" : "disabled"}>${enough ? T("start") : T("need_players", { n: S.min_players, c: count })}</button>`
      : `<div class="dock-note">${T("waiting_host")}</div>`);
  }

  function infoBlocks() {
    if (!S.catastrophe) return "";
    return `<div class="dispatch">
        <div class="dp-head"><span>${T("dispatch")}</span><span>${T("round")} ${S.round}</span></div>
        <h2>${esc(S.catastrophe.title)}</h2>
        <p>${esc(S.catastrophe.text)}</p>
      </div>
      <div class="blueprint">
        <div class="bp-title">${T("bunker")}</div>
        <div class="bp-specs">
          <div><span>${T("area")}</span><b>${esc(S.bunker.size)}</b></div>
          <div><span>${T("stay")}</span><b>${esc(S.bunker.duration)}</b></div>
          <div><span>${T("seats")}</span><b>${S.seats}</b></div>
        </div>
        <ul class="bp-rooms">${S.bunker.features.map((f) => `<li>${esc(f)}</li>`).join("")}</ul>
      </div>`;
  }

  function gameCard(a, value, { stamp = null, action = "", fresh = false } = {}) {
    return `<div class="gcard ${CAT[a]} ${fresh ? "flip-in" : ""}">
      <div class="gc-band">${I18N[lang].attrs[a]}</div>
      <div class="gc-val">${esc(value)}</div>
      ${stamp ? `<div class="stamp ${stamp}">${T(stamp === "open" ? "st_open" : "st_secret")}</div>` : ""}
      ${action}
    </div>`;
  }

  function myCardsBlock() {
    if (!S.my_cards) return "";
    const canReveal = S.phase === "reveal" && S.my_alive && !S.my_revealed_this_round;
    let hint = "";
    if (!S.my_alive) hint = T("you_out");
    else if (S.phase === "reveal") hint = S.my_revealed_this_round ? T("revealed_wait") : (S.round === 1 ? T("reveal_hint_first") : T("reveal_hint"));
    else if (S.phase === "vote") hint = T("vote_go_players");
    return `${hint ? `<div class="hint ${canReveal ? "act" : ""}">${hint}</div>` : ""}
      <div class="hand">
      ${ATTRS.map((a) => {
        const open = S.my_revealed.includes(a);
        const allowed = canReveal && !open && (S.round !== 1 || a === "profession");
        return gameCard(a, S.my_cards[a], {
          stamp: open ? "open" : "secret",
          fresh: freshAttrs.includes(a),
          action: allowed ? `<button class="gc-btn" data-act="reveal" data-attr="${a}">${T("reveal")}</button>` : "",
        });
      }).join("")}
      </div>
      ${specialBlock()}`;
  }

  function dossier(p, { finished = false } = {}) {
    const tags = [];
    if (p.alive && S.phase === "reveal" && p.revealed_this_round) tags.push(`<span class="tag ok">${T("revealed_round")}</span>`);
    else if (p.alive && S.phase === "vote" && p.voted) tags.push(`<span class="tag ok">${T("voted")} ✓</span>`);
    if (p.is_host) tags.push(`<span class="tag host">${T("host")}</span>`);
    if (p.id === S.me) tags.push(`<span class="tag">${T("you")}</span>`);
    if (!p.online) tags.push(`<span class="tag off">${T("offline")}</span>`);
    if (p.immune) tags.push(`<span class="tag sp">🛡 ${T("immune")}</span>`);
    if (p.special_used && p.special) tags.push(`<span class="tag sp">★ ${esc((S.special_names || {})[p.special] || p.special)}</span>`);
    const intel = (S.my_intel || []).filter((i) => i.target === p.id && p.revealed[i.attr] === undefined);
    const opened = ATTRS.filter((a) => p.revealed[a] !== undefined);
    const hidden = ATTRS.length - opened.length;
    const v = S.phase === "vote" && S.vote;
    const canVoteHere = v && S.my_alive && p.alive && p.id !== S.me && v.candidates.includes(p.id);
    const chosen = v && v.my_vote === p.id;
    const dim = v && p.alive && !v.candidates.includes(p.id);
    const stamp = !p.alive ? `<div class="stamp big out">${T("st_out")}</div>`
      : finished ? `<div class="stamp big safe">${T("st_safe")}</div>` : "";
    return `<article class="dossier ${p.alive ? "" : "is-out"} ${chosen ? "chosen" : ""} ${dim ? "dim" : ""}">
      <div class="ds-tab">${esc(p.name)}</div>
      <div class="ds-body">
        <div class="ds-head">${photo(p.name)}<div class="ds-tags">${tags.join("")}</div></div>
        ${opened.map((a) => `<div class="strip ${CAT[a]}"><span class="s-cat">${I18N[lang].attrs[a]}</span><span class="s-val">${esc(p.revealed[a])}</span></div>`).join("")}
        ${intel.map((i) => `<div class="strip intel ${CAT[i.attr]}"><span class="s-cat">🕵 ${I18N[lang].attrs[i.attr]}</span><span class="s-val">${esc(i.value)} <em>(${T("intel_only_you")})</em></span></div>`).join("")}
        ${hidden ? `<div class="backs"><div class="deck">${Array.from({ length: Math.min(hidden, 5) }, () => `<i></i>`).join("")}</div><span>${T("hidden_n", { n: hidden })}</span></div>` : ""}
        ${canVoteHere ? `<button class="btn vote-btn ${chosen ? "chosen" : ""}" data-act="vote" data-id="${p.id}">${chosen ? T("my_choice") : T("vote_btn")}</button>` : ""}
      </div>
      ${stamp}
    </article>`;
  }

  function voteBanner() {
    if (S.phase !== "vote" || !S.vote) return "";
    const v = S.vote;
    const pct = v.total ? Math.round((v.voted / v.total) * 100) : 0;
    return `<div class="vote-banner">
      <div class="vb-top"><b>${v.revote ? T("revote_title") : T("vote_title")}</b><span>${T("votes_progress", { a: v.voted, b: v.total })}</span></div>
      <div class="gauge"><div style="width:${pct}%"></div></div>
      <div class="vb-note">${S.my_alive ? (v.my_vote ? T("your_vote") : T("vote_banner")) : T("you_out")}</div>
      ${S.my_double ? `<div class="vb-note" style="color:#ffd27a;margin-top:4px">★ ${T("double_on")}</div>` : ""}
    </div>`;
  }

  function sortedPlayers() {
    return [...S.players.filter((p) => p.alive), ...S.players.filter((p) => !p.alive)];
  }

  function logBlock() {
    if (!S.log || !S.log.length) return "";
    return `<div class="logbook"><div class="lb-head">${T("log")}</div>
      ${S.log.slice(-5).reverse().map((e) => `<div class="lb-row">${evText(e)}</div>`).join("")}</div>`;
  }

  function counters(alive) {
    return `<div class="plate">
      <div class="ctr"><b>${S.round}</b><span>${T("round")}</span></div>
      <div class="ctr"><b>${S.seats}</b><span>${T("seats")}</span></div>
      <div class="ctr"><b>${alive}</b><span>${T("alive")}</span></div>
    </div>`;
  }

  function renderGame() {
    const isHost = S.host_id === S.me;
    const alive = S.players.filter((p) => p.alive);
    const revealedCount = alive.filter((p) => p.revealed_this_round).length;

    let hostBar = "";
    if (isHost && S.phase === "reveal") {
      const label = S.all_revealed ? T("start_vote") : T("start_vote_wait", { a: revealedCount, b: alive.length });
      hostBar = `<button class="btn ${S.all_revealed ? "primary" : "steel"}" data-act="start_vote">${label}</button>`;
    } else if (isHost && S.phase === "vote") {
      hostBar = `<button class="btn steel" data-act="end_vote">${T("end_vote")}</button>`;
    }
    const voteDot = S.phase === "vote" && S.my_alive && !S.vote.my_vote ? '<span class="dot" aria-hidden="true"></span>' : "";

    app.innerHTML = `<div class="screen">
      ${topbar()}
      ${counters(alive.length)}
      <nav class="tabs" role="tablist">
        <button role="tab" class="${tab === "cards" ? "on" : ""}" data-act="tab" data-tab="cards">${T("my_cards")}</button>
        <button role="tab" class="${tab === "players" ? "on" : ""}" data-act="tab" data-tab="players">${T("all_players")}${voteDot}</button>
        <button role="tab" class="${tab === "info" ? "on" : ""}" data-act="tab" data-tab="info">${T("bunker")}</button>
      </nav>
      ${tab === "cards" ? myCardsBlock() : ""}
      ${tab === "players" ? voteBanner() + sortedPlayers().map((p) => dossier(p)).join("") : ""}
      ${tab === "info" ? infoBlocks() : ""}
      ${logBlock()}
    </div>`;
    setDock(hostBar);
    freshAttrs = [];
  }

  function renderFinished() {
    const isHost = S.host_id === S.me;
    const alive = S.players.filter((p) => p.alive);
    const out = S.players.filter((p) => !p.alive);
    app.innerHTML = `<div class="screen">
      ${topbar()}
      <div class="final">
        <div class="final-head">${T("game_over")}</div>
        <h2>${T("survivors")}: ${alive.length}</h2>
        <p>${esc(S.catastrophe ? S.catastrophe.title : "")}, ${esc(S.bunker ? S.bunker.duration : "")}</p>
      </div>
      ${alive.map((p) => dossier(p, { finished: true })).join("")}
      ${out.length ? `<div class="section-label">${T("eliminated_list")}: ${out.length}</div>` : ""}
      ${out.map((p) => dossier(p)).join("")}
    </div>`;
    setDock(isHost ? `<button class="btn primary" data-act="start">${T("play_again")}</button>` : "");
  }

  // ---------------- hodisalar ----------------
  document.addEventListener("click", (e) => {
    const el = e.target.closest("[data-act]");
    if (!el) return;
    const act = el.dataset.act;
    haptic();
    switch (act) {
      case "lang":
        lang = el.dataset.lang;
        localStorage.setItem("bunker_lang", lang);
        document.documentElement.lang = lang;
        send({ type: "lang", lang });
        if (!IN_TG && !params.get("dev_user")) renderNoAuth();
        else if (!gotFirstState) renderConnecting();
        else render();
        break;
      case "create": { const n = readNick(); if (n) send({ type: "create", name: n }); break; }
      case "join": {
        const code = (document.getElementById("code").value || "").trim().toUpperCase();
        if (!code) { document.getElementById("code").focus(); break; }
        const n = readNick();
        if (n) send({ type: "join", code, name: n });
        break;
      }
      case "edit-nick": {
        const me = S && S.players.find((p) => p.id === S.me);
        modalEl.innerHTML = `<div class="box">
          <h2>${T("edit_nick")}</h2>
          <input id="nick-edit" class="nick-input" maxlength="20" value="${esc(me ? me.name : nick)}" autocomplete="nickname">
          <div class="m-actions">
            <button class="btn ink sm" data-act="close-modal">${T("cancel")}</button>
            <button class="btn primary sm" data-act="save-nick">${T("save")}</button>
          </div></div>`;
        modalEl.classList.remove("hidden");
        setTimeout(() => { const i = document.getElementById("nick-edit"); if (i) { i.focus(); i.select(); } }, 50);
        break;
      }
      case "save-nick": {
        const v = cleanNick(document.getElementById("nick-edit").value);
        if (v.length < 2) { toast(I18N[lang].err.bad_name); break; }
        nick = v;
        try { localStorage.setItem("bunker_nick", v); } catch (_) {}
        send({ type: "rename", name: v });
        modalEl.classList.add("hidden");
        break;
      }
      case "leave": confirmBox(T("leave_confirm"), () => send({ type: "leave" })); break;
      case "start": send({ type: "start" }); break;
      case "kick": send({ type: "kick", target: Number(el.dataset.id) }); break;
      case "reveal": send({ type: "reveal", attr: el.dataset.attr }); break;
      case "start_vote": send({ type: "start_vote" }); break;
      case "end_vote": send({ type: "end_vote" }); break;
      case "vote": send({ type: "vote", target: Number(el.dataset.id) }); break;
      case "tab": tab = el.dataset.tab; render(); break;
      case "close-modal": modalEl.classList.add("hidden"); break;
      case "reload": location.reload(); break;
      case "use-special": openSpecialPicker(); break;
      case "special-target": {
        const id = Number(el.dataset.id);
        if (S.my_special && S.my_special.key === "swap") { pickSpecialAttr(id); break; }
        modalEl.classList.add("hidden");
        send({ type: "special", target: id });
        break;
      }
      case "special-attr":
        modalEl.classList.add("hidden");
        send({ type: "special", target: spTarget, attr: el.dataset.attr });
        break;
      case "copy":
        (navigator.clipboard ? navigator.clipboard.writeText(S.code) : Promise.reject())
          .then(() => toast(T("copied"))).catch(() => toast(S.code));
        break;
      case "invite": {
        if (!botUsername) {
          fetch("/api/config").then((r) => r.json()).then((c) => {
            botUsername = c.bot_username;
            if (botUsername) el.click();
            else toast(S.code);
          }).catch(() => toast(S.code));
          break;
        }
        const link = botUsername ? `https://t.me/${botUsername}?start=${S.code}` : S.code;
        const text = T("invite_text", { code: S.code });
        const share = `https://t.me/share/url?url=${encodeURIComponent(link)}&text=${encodeURIComponent(text)}`;
        try { navigator.clipboard && navigator.clipboard.writeText(link); } catch (_) {}
        if (tg && tg.openTelegramLink && IN_TG) tg.openTelegramLink(share);
        else window.open(share, "_blank");
        break;
      }
    }
  });

  document.addEventListener("keydown", (e) => {
    if (e.key === "Enter" && e.target.id === "code") document.querySelector('[data-act="join"]').click();
    if (e.key === "Enter" && e.target.id === "nick-edit") document.querySelector('[data-act="save-nick"]').click();
    if (e.key === "Enter" && e.target.id === "nick") {
      const b = document.querySelector(pendingRoom ? '[data-act="join"]' : '[data-act="create"]');
      if (b) b.click();
    }
  });

  // ---------------- ishga tushirish ----------------
  function initTelegramUi() {
    tg = (window.Telegram && window.Telegram.WebApp) || null;
    if (!tg) return;
    try { tg.ready(); tg.expand(); } catch (_) {}
    try { tg.setHeaderColor("#232620"); tg.setBackgroundColor("#232620"); } catch (_) {}
    try { tg.disableVerticalSwipes && tg.disableVerticalSwipes(); } catch (_) {}
  }
  // SDK async yuklanadi — tayyor bo'lganda tebranish, ranglar va h.k. yoqiladi
  if (window.Telegram && window.Telegram.WebApp) initTelegramUi();
  else {
    const sdk = document.getElementById("tg-sdk");
    if (sdk) sdk.addEventListener("load", initTelegramUi);
  }
  document.documentElement.lang = lang;

  fetch("/api/config").then((r) => r.json()).then((c) => { botUsername = c.bot_username; }).catch(() => {});

  if (IN_TG || params.get("dev_user")) { renderConnecting(); connect(); }
  else renderNoAuth();

  // Ulanishni tirik saqlash
  setInterval(() => send({ type: "ping" }), 25000);
})();
