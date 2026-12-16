# Bunker'ni serverga qo'yish

Barbershop ishlab turgan serverga qo'yiladi. Ular bir-biriga xalaqit bermaydi:
barbershop o'z portida, Bunker `127.0.0.1:8010` da, ikkalasi ham bitta Nginx orqali ochiladi.

Kerak bo'ladi: Docker (docker compose bilan), Nginx, certbot, subdomen (masalan `bunker.barber.uz`).

---

## ⚠️ 0. Avval: Mac'dagi botni to'xtating

Bitta bot tokeni bilan bot **faqat bitta joyda** ishlay oladi. Mac'da `./start.sh` ochiq qolsa,
serverdagi bot Telegram'dan xabar ololmaydi (`TelegramConflictError` xatosi).
Mac terminalida **Ctrl+C** bosing.

---

## 1. Kodni GitHub'ga yuklash (Mac'da)

```bash
cd ~/PycharmProjects/bunker-bot
git status                 # .env va data/ ro'yxatda BO'LMASLIGI kerak
git add .
git commit -m "To'lov, statistika, yangi dizayn, server sozlamalari"
git push
```

`.env` (token) va `data/` (to'lovlar bazasi) `.gitignore` da bor — GitHub'ga chiqmaydi.

## 2. Serverga yuklab olish

```bash
cd ~
git clone git@github.com:samar1dd1n/bunker-bot.git
cd bunker-bot
```

## 3. `.env` faylini yaratish

```bash
cp .env.example .env
nano .env
```

Albatta to'ldiring:

| Sozlama | Qiymat |
|---|---|
| `BOT_TOKEN` | @BotFather'dan olingan token |
| `WEBAPP_URL` | `https://bunker.barber.uz` (o'z subdomeningiz, oxirida `/` siz) |
| `DEV_MODE` | `false` — **albatta!** |
| `ADMIN_IDS` | `7030901988` |
| `MIN_PLAYERS` | `4` (o'yin uchun to'g'ri qiymat; Mac'da sinash uchun 2 edi) |

Qolganlari (narx 20 ⭐, 24 soat, birinchi xona bepul, avtomatik qaytarish) tayyor holda turibdi.

Saqlash: `Ctrl+O`, `Enter`, chiqish: `Ctrl+X`.

## 4. Ishga tushirish

```bash
docker compose up -d --build
docker compose logs -f        # chiqish: Ctrl+C (bot to'xtamaydi)
```

Jurnalda shu qatorlar chiqishi kerak:
```
Ma'lumotlar bazasi: /app/data/bunker.db
Bot @sizning_bot ishga tushdi
```
`⚠️` bilan boshlangan qator chiqsa — `.env` da nima noto'g'ri ekanini o'sha qatorning o'zi aytadi.

Tekshirish: `curl http://127.0.0.1:8010/health` → `{"ok":true,...}`

## 5. Subdomen (domen sotib olingan saytda)

DNS bo'limida yangi yozuv:

| Turi | Nomi | Qiymati |
|---|---|---|
| A | bunker | serveringiz IP'si |

5–30 daqiqa kuting. Tekshirish: `ping bunker.barber.uz` server IP'sini ko'rsatsin.

## 6. Nginx

```bash
sudo cp deploy/nginx-bunker.conf /etc/nginx/sites-available/bunker
sudo sed -i 's/BUNKER_DOMAIN/bunker.barber.uz/g' /etc/nginx/sites-available/bunker
sudo ln -s /etc/nginx/sites-available/bunker /etc/nginx/sites-enabled/
sudo nginx -t                 # "syntax is ok" va "test is successful" chiqmaguncha DAVOM ETMANG
sudo systemctl reload nginx
```

`nginx -t` xato bersa, `reload` qilmang — aks holda barbershop ham to'xtashi mumkin.
Xatoni tuzatish uchun: `sudo rm /etc/nginx/sites-enabled/bunker` va qaytadan.

## 7. SSL (https)

```bash
sudo certbot --nginx -d bunker.barber.uz
```

Tekshirish: telefonda `https://bunker.barber.uz` ni oching — bosh sahifa chiqishi kerak.

## 8. Telegram'da sinash

Bot menyu tugmasini o'zi sozlaydi (`WEBAPP_URL` dan oladi). Botga `/start` yozing → "O'ynash".

Tekshirish ro'yxati:
- [ ] Mini App tez ochiladi
- [ ] Xona ochiladi, do'st kod/link orqali qo'shiladi
- [ ] Ikkinchi akkauntda 2-xona uchun to'lov oynasi chiqadi
- [ ] `/stats` ishlaydi
- [ ] `/paysupport` tugmalari ishlaydi

---

## Kundalik buyruqlar (serverda, `~/bunker-bot` ichida)

| Nima qilish | Buyruq |
|---|---|
| Jurnalni ko'rish | `docker compose logs -f --tail 100` |
| Holatini ko'rish | `docker compose ps` (`healthy` bo'lishi kerak) |
| Qayta ishga tushirish | `docker compose restart` |
| To'xtatish | `docker compose down` |
| Resurs sarfi | `docker stats bunker-bot` |

## Yangilash (Mac'da o'zgartirib, serverga olib kelish)

```bash
# Mac'da
git add . && git commit -m "..." && git push
# Serverda
cd ~/bunker-bot && git pull && docker compose up -d --build
```

Yangilanganda **o'ynab turgan xonalar yopiladi** (xonalar xotirada turadi).
To'lovlar, ruxsatlar va statistika saqlanib qoladi. Yangilashni kechasi, kam odam o'ynayotganda qiling
(`/stats` dagi "Hozir onlayn" ni tekshiring).

## Zaxira nusxa (to'lovlar bazasi)

Hamma muhim ma'lumot bitta faylda: `~/bunker-bot/data/bunker.db`. Kuniga bir marta nusxa olish:

```bash
crontab -e
```
oxiriga qo'shing (har kuni 04:30 da, oxirgi 14 kunlik nusxa saqlanadi):
```
30 4 * * * cd ~/bunker-bot && docker compose exec -T bunker python -c "import sqlite3,os,glob,time; os.makedirs('/app/data/backups',exist_ok=True); s=sqlite3.connect('/app/data/bunker.db'); d=sqlite3.connect(time.strftime('/app/data/backups/bunker-\%Y-\%m-\%d.db')); s.backup(d); d.close(); [os.remove(f) for f in sorted(glob.glob('/app/data/backups/*.db'))[:-14]]"
```
Nusxalar: `~/bunker-bot/data/backups/`. Ularni vaqti-vaqti bilan o'z kompyuteringizga ham ko'chirib oling.

## Muammolar

| Belgi | Sabab va yechim |
|---|---|
| Jurnalda `TelegramConflictError` | Bot boshqa joyda ham ishlayapti (Mac?). U yerda to'xtating |
| Mini App oq ekran / "ulanmoqda" | Nginx'da `Upgrade` qatorlari yo'q yoki `WEBAPP_URL` noto'g'ri |
| `502 Bad Gateway` | Konteyner ishlamayapti: `docker compose ps`, `docker compose logs` |
| Telegram "web app url is invalid" | `WEBAPP_URL` `https://` bilan boshlanmaydi yoki SSL hali yo'q |
| To'lov oynasi chiqmaydi | Jurnalda `invoice yaratib bo'lmadi` — tokenni tekshiring |
| `/stats` javob bermaydi | `.env` da `ADMIN_IDS` to'g'rimi, keyin `docker compose up -d` |
