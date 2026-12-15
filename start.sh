#!/bin/bash
# Bunker botni Mac'da bitta buyruq bilan ishga tushirish:   ./start.sh
# 1) venv  2) cloudflared tunnel  3) server + bot  4) server va tunnel ishlashini tekshirish
# --- butun skript avval to'liq o'qiladi (ishlab turganda fayl o'zgarsa ham buzilmaydi)
{
cd "$(dirname "$0")"
PORT=8000

if [ ! -f .env ]; then cp .env.example .env; fi
if ! grep -Eq '^BOT_TOKEN=[0-9]+:.+' .env; then
  echo "❌ .env faylida BOT_TOKEN yo'q. Ochish uchun:  open -e .env"
  exit 1
fi

# 1) Python muhiti
if [ ! -d venv ]; then
  echo "📦 venv yaratilmoqda..."
  python3 -m venv venv || exit 1
fi
source venv/bin/activate
pip install -q --disable-pip-version-check -r requirements.txt || { echo "❌ Kutubxonalar o'rnatilmadi"; exit 1; }

# 2) cloudflared
if ! command -v cloudflared >/dev/null 2>&1; then
  if command -v brew >/dev/null 2>&1; then
    echo "📦 cloudflared o'rnatilmoqda..."
    brew install cloudflared || exit 1
  else
    echo "❌ cloudflared topilmadi. O'rnating: brew install cloudflared"
    exit 1
  fi
fi

# Oldingi ishga tushirishdan qolgan jarayonlarni to'xtatish
lsof -ti tcp:$PORT 2>/dev/null | xargs kill 2>/dev/null
pkill -f "cloudflared tunnel" 2>/dev/null
sleep 1

LOG=$(mktemp "${TMPDIR:-/tmp}/bunker-tunnel.XXXXXX")
SRV_PID=""
cleanup() {
  [ -n "$SRV_PID" ] && kill "$SRV_PID" 2>/dev/null
  kill "$CF_PID" 2>/dev/null
  rm -f "$LOG"
}
trap cleanup EXIT
trap "echo; echo \"⏹ To'xtatildi\"; exit 0" INT TERM

# 127.0.0.1 (localhost emas) — macOS'da localhost IPv6 (::1) bo'lib qolishi mumkin
# --protocol http2: QUIC (UDP) ba'zi provayderlarda to'siladi, HTTPS (TCP 443) barqarorroq
cloudflared tunnel --protocol http2 --url "http://127.0.0.1:$PORT" --no-autoupdate > "$LOG" 2>&1 &
CF_PID=$!

echo "🌐 HTTPS tunnel ochilmoqda..."
URL=""
for i in $(seq 1 60); do
  URL=$(grep -Eo 'https://[a-z0-9-]+\.trycloudflare\.com' "$LOG" | head -1)
  [ -n "$URL" ] && break
  sleep 0.5
done
if [ -z "$URL" ]; then
  echo "❌ Tunnel ochilmadi. cloudflared xabari:"; tail -20 "$LOG"; exit 1
fi

echo "🔌 Tunnel Cloudflare'ga ulanmoqda..."
REG=""
for i in $(seq 1 90); do
  if grep -Eq "Registered tunnel connection|Connection [0-9a-f-]+ registered" "$LOG"; then REG=1; break; fi
  sleep 0.5
done
if [ -z "$REG" ]; then
  echo "❌ Tunnel Cloudflare'ga ulanmadi (45 soniya). Internetni tekshirib, ./start.sh ni qayta ishga tushiring."
  echo "   cloudflared xabari:"; grep -E "ERR|WRN|error" "$LOG" | tail -8; tail -4 "$LOG"
  exit 1
fi
echo "✓ Tunnel ulandi"

# 3) .env ni yangilash va serverni ishga tushirish
sed -i '' "s#^WEBAPP_URL=.*#WEBAPP_URL=$URL#" .env
sed -i '' "s#^DEV_MODE=.*#DEV_MODE=false#" .env

uvicorn app.main:app --host 127.0.0.1 --port $PORT &
SRV_PID=$!

# 4a) Server o'zi ishlayaptimi?
for i in $(seq 1 40); do
  curl -fs -m 2 "http://127.0.0.1:$PORT/health" >/dev/null 2>&1 && break
  sleep 0.5
done
if ! curl -fs -m 2 "http://127.0.0.1:$PORT/health" >/dev/null 2>&1; then
  echo "❌ Server ishga tushmadi — yuqoridagi xatoni ko'ring."
  exit 1
fi
echo "✓ Server ishlayapti"

# 4b) Tunnel internetdan ochiladimi? Mac'ning DNS keshini chetlab o'tish uchun Cloudflare DNS (DoH) ishlatiladi
echo "⏳ Tunnel internetda tekshirilmoqda (1 daqiqagacha)..."
OK=""; LAST=""
DOH=""; curl --help all 2>/dev/null | grep -q -- "--doh-url" && DOH="--doh-url https://cloudflare-dns.com/dns-query"
for i in $(seq 1 30); do
  LAST=$(curl -sS -m 5 -o /dev/null -w "%{http_code}" $DOH "$URL/health" 2>&1)
  [ "$LAST" = "200" ] && { OK=1; break; }
  sleep 2
done
if [ -z "$OK" ]; then
  echo "⚠️  Tekshiruv o'tmadi ($LAST), lekin tunnel ulangan — Telegram'da baribir sinab ko'ring."
  echo "   Ochilmasa: Ctrl+C va ./start.sh ni qayta ishga tushiring."
fi

echo ""
echo "✅ Hammasi tayyor! Mini App: $URL"
echo "🤖 Endi Telegram'da botga /start yozing va YANGI xabardagi tugmani bosing."
echo "   (eski xabarlardagi tugmalar ishlamaydi)  To'xtatish: Ctrl+C"
echo ""
wait "$SRV_PID"
exit
}
