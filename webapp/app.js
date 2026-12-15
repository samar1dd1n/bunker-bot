(() => {
  "use strict";

  const tg = window.Telegram && window.Telegram.WebApp;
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
        "Bunkerga o'yinchilarning 25 foizi kiradi (4 kishigacha bo'lsa — yarmi). Shuncha o'yinchi qolganda o'yin tugaydi.",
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
      reconnecting: "Qayta ulanmoqda…", kicked_you: "Sizni xonadan chiqarishdi", pass_title: "Bunkerga ruxsatnoma", votes_n: "{n} ta ovoz bilan", pass_sub: "Shu kodni do'stlaringizga yuboring", dispatch: "Favqulodda xabar", st_open: "Ochiq", st_secret: "Maxfiy", st_out: "Chiqarildi", st_safe: "Bunkerda", hidden_n: "{n} ta karta yopiq", vote_go_players: "Ovoz berish \"O'yinchilar\" bo'limida", chat: "Chat", chat_ph: "Xabar yozing…", chat_empty: "Hali xabar yo'q. Birinchi bo'lib yozing!", vote_btn: "Ovoz berish", my_choice: "Ovozingiz", vote_banner: "Kim bunkerdan chiqib ketishi kerak? Pastdagi o'yinchiga ovoz bering.",
      invite_text: "Bunker o'ynaymiz! Xona kodi: {code}",
      attrs: { profession: "Kasb", bio: "Biologiya", health: "Sog'liq", hobby: "Hobbi", phobia: "Fobiya", baggage: "Bagaj", fact: "Fakt" },
      ev: {
        joined: "{name} qo'shildi", left: "{name} chiqib ketdi", kicked: "{name} chiqarib yuborildi",
        new_host: "{name} yangi boshlovchi", game_started: "O'yin boshlandi! Bunkerda {seats} ta joy bor",
        revealed: "{name} kartasini ochdi: {attr}", vote_started: "Ovoz berish boshlandi",
        tie: "Durang: {names}", eliminated: "{name} bunkerdan chiqarildi", finished: "O'yin tugadi",
      },
      err: {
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
        "В бункер попадают 25% игроков (если игроков до 4 — половина). Игра заканчивается, когда их остаётся столько.",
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
      reconnecting: "Переподключение…", kicked_you: "Вас исключили из комнаты", pass_title: "Пропуск в бункер", votes_n: "Голосов против: {n}", pass_sub: "Отправьте этот код друзьям", dispatch: "Экстренное сообщение", st_open: "Открыто", st_secret: "Секретно", st_out: "Выбыл", st_safe: "В бункере", hidden_n: "Закрытых карт: {n}", vote_go_players: "Голосование — во вкладке «Игроки»", chat: "Чат", chat_ph: "Написать сообщение…", chat_empty: "Сообщений пока нет. Напишите первым!", vote_btn: "Голосовать", my_choice: "Ваш голос", vote_banner: "Кто должен покинуть бункер? Проголосуйте за игрока ниже.",
      invite_text: "Играем в Бункер! Код комнаты: {code}",
      attrs: { profession: "Профессия", bio: "Биология", health: "Здоровье", hobby: "Хобби", phobia: "Фобия", baggage: "Багаж", fact: "Факт" },
      ev: {
        joined: "{name} присоединился", left: "{name} вышел", kicked: "{name} исключён",
        new_host: "{name} — новый ведущий", game_started: "Игра началась! Мест в бункере: {seats}",
        revealed: "{name} открыл карту: {attr}", vote_started: "Началось голосование",
        tie: "Ничья: {names}", eliminated: "{name} покидает бункер", finished: "Игра окончена",
      },
      err: {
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
        "25% of players get into the bunker (half, if there are 4 or fewer). The game ends when that many are left.",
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
      reconnecting: "Reconnecting…", kicked_you: "You were removed from the room", pass_title: "Bunker pass", votes_n: "{n} votes against", pass_sub: "Send this code to your friends", dispatch: "Emergency broadcast", st_open: "Revealed", st_secret: "Classified", st_out: "Kicked out", st_safe: "Safe inside", hidden_n: "{n} cards hidden", vote_go_players: "Voting is in the Players tab", chat: "Chat", chat_ph: "Write a message…", chat_empty: "No messages yet. Say something!", vote_btn: "Vote", my_choice: "Your vote", vote_banner: "Who should leave the bunker? Vote for a player below.",
      invite_text: "Let's play Bunker! Room code: {code}",
      attrs: { profession: "Profession", bio: "Biology", health: "Health", hobby: "Hobby", phobia: "Phobia", baggage: "Baggage", fact: "Fact" },
      ev: {
        joined: "{name} joined", left: "{name} left", kicked: "{name} was removed",
        new_host: "{name} is the new host", game_started: "Game started! The bunker has {seats} seats",
        revealed: "{name} revealed: {attr}", vote_started: "Voting started",
        tie: "Tie: {names}", eliminated: "{name} leaves the bunker", finished: "Game over",
      },
      err: {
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
  const tgLang = tg && tg.initDataUnsafe && tg.initDataUnsafe.user && tg.initDataUnsafe.user.language_code;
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
    (tg && tg.initDataUnsafe && tg.initDataUnsafe.start_param) || params.get("room") || null;
  if (pendingRoom) pendingRoom = pendingRoom.toUpperCase();

  const app = document.getElementById("app");
  const chatBox = document.getElementById("chatbox");
  const chatList = document.getElementById("chat-list");
  const dock = document.getElementById("dock");
  const dockActions = document.getElementById("dock-actions");
  const chatForm = document.getElementById("chat-form");
  const chatInput = document.getElementById("chat-input");
  let chatMsgs = [];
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
    if (tg && tg.showConfirm && tg.initData) tg.showConfirm(text, (ok) => ok && cb());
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
    let s = tpl;
    for (const [k, v] of Object.entries(vars)) s = s.split(`{${k}}`).join(esc(v));
    return s;
  }

  // ---------------- ulanish ----------------
  function connect() {
    const proto = location.protocol === "https:" ? "wss" : "ws";
    ws = new WebSocket(`${proto}://${location.host}/ws`);

    ws.onopen = () => {
      retry = 0;
      freshConnect = true;
      const auth = { type: "auth", lang };
      if (tg && tg.initData) auth.init_data = tg.initData;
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
      } else if (msg.type === "chat") {
        onChat(msg.msg);
      } else if (msg.type === "kicked") {
        toast(T("kicked_you"));
      }
    };

    ws.onclose = (ev) => {
      if (ev.code === 4001) { renderNoAuth(); return; }
      if (ev.code === 4000) return; // boshqa oynada ochildi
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
      if (pendingRoom && (!S || S.code !== pendingRoom)) {
        send({ type: "join", code: pendingRoom });
      }
      pendingRoom = null;
    }
    if (S && prev && prev.phase !== S.phase && S.phase === "reveal" && S.round === 1) tab = "cards";
    if (S && S.phase === "vote" && (!prev || prev.phase !== "vote")) tab = "players";
    if (S && prev && prev.my_revealed && S.my_revealed && prev.code === S.code)
      freshAttrs = S.my_revealed.filter((a) => !prev.my_revealed.includes(a));
    if (S && S.chat) setChat(S.chat);
    if (!S) setChat([]);
    checkResultPopup();
    freshConnect = false;
    try {
      if (tg && tg.initData) {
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
    } else if (r.tie) {
      notify("warning");
      modal(`<div class="m-scale">⚖</div><h2>${T("tie_title")}</h2>
        <div class="m-note">${T("tie_text", { names: r.tie.map((id) => esc(playerName(id))).join(", ") })}</div>`);
    }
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
    if (scroll) window.scrollTo({ top: document.documentElement.scrollHeight, behavior: "smooth" });
  }

  function setChat(list) {
    const changed = list.length !== chatMsgs.length ||
      (list.length && chatMsgs.length && list[list.length - 1].id !== chatMsgs[chatMsgs.length - 1].id);
    chatMsgs = list.slice();
    if (changed) renderChat(false);
  }

  function onChat(m) {
    if (chatMsgs.some((x) => x.id === m.id)) return;
    const stick = nearBottom();
    chatMsgs.push(m);
    if (chatMsgs.length > 100) chatMsgs.shift();
    const mine = S && m.uid === S.me;
    renderChat(stick || mine);
    if (!mine) {
      haptic("soft");
      if (!stick) toast(`💬 ${m.name}: ${m.text.slice(0, 60)}`);
    }
  }

  function setDock(html) {
    dockActions.innerHTML = html;
    const inRoom = !!S;
    dock.classList.toggle("hidden", !inRoom);
    chatBox.classList.toggle("hidden", !inRoom);
    document.body.classList.toggle("in-room", inRoom);
    if (inRoom) renderChat(false);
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
    const typed = (document.getElementById("code") || {}).value || "";
    setDock("");
    app.innerHTML = `<div class="screen">
      ${topbar()}
      <div class="hero">${VAULT_SVG}<h1 class="title">Bunker</h1><p class="tagline">${T("tagline")}</p></div>
      <div class="stack">
        <button class="btn primary big" data-act="create">${T("create")}</button>
        <div class="join-row">
          <input id="code" class="code-input" maxlength="6" placeholder="${T("code_ph")}" value="${esc(typed)}" autocomplete="off" aria-label="${T("code_ph")}">
          <button class="btn steel" data-act="join">${T("join")}</button>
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
      </div>`;
  }

  function dossier(p, { finished = false } = {}) {
    const tags = [];
    if (p.alive && S.phase === "reveal" && p.revealed_this_round) tags.push(`<span class="tag ok">${T("revealed_round")}</span>`);
    else if (p.alive && S.phase === "vote" && p.voted) tags.push(`<span class="tag ok">${T("voted")} ✓</span>`);
    if (p.is_host) tags.push(`<span class="tag host">${T("host")}</span>`);
    if (p.id === S.me) tags.push(`<span class="tag">${T("you")}</span>`);
    if (!p.online) tags.push(`<span class="tag off">${T("offline")}</span>`);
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
        if (!(tg && tg.initData) && !params.get("dev_user")) renderNoAuth();
        else render();
        break;
      case "create": send({ type: "create" }); break;
      case "join": {
        const code = (document.getElementById("code").value || "").trim().toUpperCase();
        if (code) send({ type: "join", code });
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
        if (tg && tg.openTelegramLink && tg.initData) tg.openTelegramLink(share);
        else window.open(share, "_blank");
        break;
      }
    }
  });

  document.addEventListener("keydown", (e) => {
    if (e.key === "Enter" && e.target.id === "code") document.querySelector('[data-act="join"]').click();
  });

  // ---------------- ishga tushirish ----------------
  if (tg) {
    tg.ready();
    tg.expand();
    try { tg.setHeaderColor("#0f1112"); tg.setBackgroundColor("#0f1112"); } catch (_) {}
    try { tg.disableVerticalSwipes && tg.disableVerticalSwipes(); } catch (_) {}
  }
  document.documentElement.lang = lang;

  fetch("/api/config").then((r) => r.json()).then((c) => { botUsername = c.bot_username; }).catch(() => {});

  if ((tg && tg.initData) || params.get("dev_user")) connect();
  else renderNoAuth();

  // Ulanishni tirik saqlash
  setInterval(() => send({ type: "ping" }), 25000);
})();
