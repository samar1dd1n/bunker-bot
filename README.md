# ☢️ Bunker — Telegram Mini App o'yini

Bu loyiha "Bunker" o'yini uchun Telegram bot va Mini App. O'yin real vaqtda, bir nechta o'yinchi bilan o'ynaladi. Interfeys va kartalar 3 tilda: o'zbek, rus va ingliz tillarida. Har bir o'yinchi o'z tilini tanlaydi va kartalarni o'sha tilda ko'radi.

**Stek:** FastAPI + WebSocket, aiogram 3, oddiy HTML/CSS/JS (framework'siz).

## O'yin qanday ishlaydi

1. Foydalanuvchi botga `/start` yozadi va **🎮 O'yinni ochish** tugmasini bosadi.
2. Mini App ichida **Xona yaratish** bosiladi. 5 belgili kod chiqadi, masalan `K7XQ3`.
3. **Do'stlarni taklif qilish** tugmasi `t.me/BOT?start=KOD` linkini ulashadi. Link orqali kirgan do'st to'g'ridan-to'g'ri shu xonaga tushadi. Kodni botga oddiy xabar qilib yozsa ham kirsa bo'ladi.
4. Boshlovchi (xonani ochgan odam) o'yinni boshlaydi. Kamida 4 o'yinchi kerak.
5. Falokat, bunker sharoiti va har bir o'yinchining 7 ta kartasi tasodifiy tanlanadi: kasb, biologiya (jins va yosh), sog'liq, hobbi, fobiya, bagaj, fakt.
6. Har raundda har kim bitta kartasini ochadi. 1-raundda hamma kasbini ochadi.
7. Boshlovchi ovoz berishni boshlaydi. Eng ko'p ovoz olgan o'yinchi chiqariladi va uning hamma kartalari ochiladi.
   Durang bo'lsa, tenglashganlar orasida qayta ovoz beriladi. Yana durang chiqsa, qur'a tashlanadi.
8. Bunkerga o'yinchilarning 25 foizi kiradi (4 kishigacha bo'lsa — yarmi). Shuncha o'yinchi qolganda o'yin tugaydi. Shundan keyin **Yana o'ynash** mumkin.

Qo'shimcha imkoniyatlar: internet uzilib qolsa avtomatik qayta ulanadi va o'yindagi joyingiz saqlanadi. Boshlovchi chiqib ketsa, boshlovchilik boshqa o'yinchiga o'tadi. Boshlovchi lobbidan o'yinchini chiqarib yubora oladi. Ba'zi o'yinchilar oflayn bo'lsa, boshlovchi ovoz berishni majburan yakunlay oladi. Eski xonalar avtomatik o'chiriladi.

## Loyiha tuzilmasi

```
app/
  main.py          FastAPI: /ws (WebSocket), /api/config, statik fayllar, botni ishga tushirish
  bot.py           aiogram 3: /start, /rules, taklif linklari, menu button
  hub.py           xonalar va ulanishlarni boshqarish, buyruqlar
  auth.py          Telegram initData imzosini tekshirish (HMAC-SHA256)
  config.py        .env sozlamalari
  game/engine.py   o'yin qoidalari (tarmoqqa bog'liq emas)
  game/cards.py    barcha kartalar (uz / ru / en)
webapp/
  index.html, style.css, app.js   Mini App interfeysi
```

## 1. Bot yaratish

1. [@BotFather](https://t.me/BotFather) → `/newbot` → token oling.
2. Mini App'ni ishga tushirish uchun **HTTPS domen** kerak, masalan `bunker.sizningdomen.uz`. Telegram HTTP manzilni ochmaydi.

## 2. Serverga o'rnatish (Docker)

> To'liq qadamma-qadam qo'llanma: **[DEPLOY.md](DEPLOY.md)** (Nginx, SSL, yangilash, zaxira nusxa, muammolar).


```bash
unzip bunker-bot.zip && cd bunker-bot
cp .env.example .env
nano .env            # BOT_TOKEN va WEBAPP_URL ni yozing
docker compose up -d --build
docker compose logs -f
```

Ilova serverda `127.0.0.1:8010` portida ishlaydi (barbershop'ning 8000-porti bilan to'qnashmasligi uchun). Uning oldiga Nginx qo'yib, SSL ulaysiz.

Tekshirish: `curl http://127.0.0.1:8010/health` → `{"ok":true,...}`

### Nginx (WebSocket uchun `Upgrade` sarlavhalari shart!)

```nginx
server {
    server_name bunker.sizningdomen.uz;

    location / {
        proxy_pass http://127.0.0.1:8010;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_read_timeout 3600s;
    }
}
```

SSL olish uchun: `sudo certbot --nginx -d bunker.sizningdomen.uz`

### Docker'siz

```bash
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --host 127.0.0.1 --port 8000 --workers 1
```

> ⚠️ **Faqat 1 ta worker ishlating.** Xonalar server xotirasida saqlanadi. Bir nechta worker ishlatilsa, ular bir-birining xonalarini ko'rmaydi.
> Bot `polling` rejimida ishlaydi, shuning uchun webhook sozlash shart emas.

### Kodni yangilash

```bash
cd bunker-bot
docker compose up -d --build
```

> Diqqat: xonalar xotirada saqlanadi, qayta ishga tushirilganda ochiq o'yinlar o'chadi.

## 3. Mac'da sinash (`start.sh`)

`./start.sh` bepul Cloudflare tunnelini ochadi, `.env` dagi `WEBAPP_URL` ni o'zi yangilaydi va serverni ishga tushiradi. Bu faqat sinash uchun: bepul tunnel manzili har safar o'zgaradi va ba'zan ishlamaydi. Doimiy o'ynash uchun serverga qo'ying.

## 4. Lokal test (Telegram'siz)

`.env` faylida `DEV_MODE=true` qiling va `MIN_PLAYERS=2` qo'ying. `BOT_TOKEN` bo'sh qolishi mumkin. Keyin:

```bash
uvicorn app.main:app --port 8000
```

Brauzerda bir nechta tab oching, har birida boshqa `dev_user` bilan:

- `http://localhost:8000/?dev_user=1&dev_name=Ali`
- `http://localhost:8000/?dev_user=2&dev_name=Vali`

Serverda `DEV_MODE=false` bo'lishi shart. Aks holda istalgan odam o'zini boshqa o'yinchi qilib ko'rsata oladi.

## Kartalarni o'zgartirish

Barcha kartalar `app/game/cards.py` faylida. Har bir element 3 tilda yoziladi: `("o'zbekcha", "русский", "english")`. Yangi kasb, falokat, bagaj va boshqalarni shu yerga qo'shsangiz bo'ladi.

## Keyinchalik qo'shish mumkin bo'lgan narsalar

- Maxsus kartalar, masalan "boshqa o'yinchi bilan sog'liq kartasini almashtirish"
- Raund uchun taymer
- Statistika va reytingni saqlash uchun Redis yoki PostgreSQL. Bu bir nechta worker ishlatish imkonini ham beradi.

## ⭐ To'lov (Telegram Stars)

- Xona ochish: **24 soatga 20 ⭐**, shu vaqt ichida cheksiz xona. Do'stlar **bepul** qo'shiladi.
- Har bir yangi foydalanuvchining **birinchi xonasi bepul** (`FREE_FIRST_ROOM=false` — o'chirish).
- Stars yetmasa, foydalanuvchi to'lov oynasining o'zida sotib oladi.
- To'lovlar `data/bunker.db` faylida saqlanadi (server qayta ishga tushsa ham yo'qolmaydi). Bu papka gitga yuklanmaydi.
- `.env`: `PASS_PRICE_STARS`, `PASS_HOURS`, `ADMIN_IDS` (sizning Telegram ID), `SUPPORT_CHAT_ID` (murojaatlar guruhi, ixtiyoriy), `AUTO_REFUND`.
- Admin buyruqlari: `/stats` — daromad; `/refund TO'LOV_ID` — pulni qaytarish. Foydalanuvchilar uchun `/paysupport`: bot to'lovni o'zi tekshiradi, xona ochmagan odamga pulni o'zi qaytaradi, qolgan savollar bot ichida admin'ga keladi — Reply qilib javob berasiz.
- Telegram'da sinash: avval `PASS_PRICE_STARS=1` qilib o'zingiz to'lab ko'ring, keyin `/refund` bilan qaytaring.
