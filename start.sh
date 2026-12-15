#!/bin/bash
# Bunker botni Mac'da ishga tushirish:
#   ./start.sh        — localhost.run tunneli (SSH orqali, standart)
#   ./start.sh cf     — Cloudflare tunneli (zaxira)
# Tunnel uzilsa — o'zi qayta ochiladi; server, xonalar va o'yinlar saqlanib qoladi.
# --- butun skript avval to'liq o'qiladi (ishlab turganda fayl o'zgarsa ham buzilmaydi)
{
cd "$(dirname "$0")"
PORT=8000
TUNNEL="${1:-lhr}"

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
if [ "$TUNNEL" = "cf" ] && ! command -v cloudflared >/dev/null 2>&1; then
  echo "📦 cloudflared o'rnatilmoqda..."; brew install cloudflared || exit 1
fi

# Oldingi ishga tushirishdan qolgan jarayonlarni to'xtatish
lsof -ti tcp:$PORT 2>/dev/null | xargs kill 2>/dev/null
pkill -f "cloudflared tunnel" 2>/dev/null
pkill -f "nokey@localhost.run" 2>/dev/null
sleep 1

LOG=$(mktemp "${TMPDIR:-/tmp}/bunker-tunnel.XXXXXX")
SRV_PID=""; TUN_PID=""; CAF_PID=""
cleanup() {
  [ -n "$TUN_PID" ] && kill "$TUN_PID" 2>/dev/null
  [ -n "$SRV_PID" ] && kill "$SRV_PID" 2>/dev/null
  [ -n "$CAF_PID" ] && kill "$CAF_PID" 2>/dev/null
  rm -f "$LOG"
}
trap cleanup EXIT
trap "echo; echo \"⏹ To'xtatildi\"; exit 0" INT TERM

# Skript ishlab turganda Mac uxlab qolmasin (aks holda tunnel uziladi)
if command -v caffeinate >/dev/null 2>&1; then
  caffeinate -dims -w $$ &
  CAF_PID=$!
fi

# 2) Server — bir marta ishga tushadi va butun vaqt ishlaydi
export ADMIN_KEY=$(LC_ALL=C tr -dc 'a-f0-9' </dev/urandom | head -c 32)
uvicorn app.main:app --host 127.0.0.1 --port $PORT &
SRV_PID=$!
for i in $(seq 1 40); do
  curl -fs -m 2 "http://127.0.0.1:$PORT/health" >/dev/null 2>&1 && break
  sleep 0.5
done
if ! curl -fs -m 2 "http://127.0.0.1:$PORT/health" >/dev/null 2>&1; then
  echo "❌ Server ishga tushmadi — yuqoridagi xatoni ko'ring."
  exit 1
fi
echo "✓ Server ishlayapti"

open_tunnel() {
  URL=""; : > "$LOG"
  if [ "$TUNNEL" = "cf" ]; then
    cloudflared tunnel --protocol http2 --url "http://127.0.0.1:$PORT" --no-autoupdate > "$LOG" 2>&1 &
    TUN_PID=$!
    for i in $(seq 1 90); do
      URL=$(grep -Eo 'https://[a-z0-9-]+\.trycloudflare\.com' "$LOG" | head -1)
      if [ -n "$URL" ] && grep -Eq "Registered tunnel connection|Connection [0-9a-f-]+ registered" "$LOG"; then return 0; fi
      kill -0 "$TUN_PID" 2>/dev/null || break
      URL=""; sleep 0.5
    done
  else
    ssh -T -o StrictHostKeyChecking=accept-new -o ServerAliveInterval=15 -o ServerAliveCountMax=3 \
        -o ExitOnForwardFailure=yes -o PubkeyAuthentication=no -o ConnectTimeout=15 \
        -R 80:127.0.0.1:$PORT nokey@localhost.run > "$LOG" 2>&1 &
    TUN_PID=$!
    for i in $(seq 1 60); do
      URL=$(grep -Eo 'https://[a-z0-9.-]+\.(lhr\.life|lhr\.rocks|localhost\.run)' "$LOG" | grep -v 'admin.localhost.run' | head -1)
      [ -n "$URL" ] && return 0
      kill -0 "$TUN_PID" 2>/dev/null || break
      sleep 0.5
    done
  fi
  kill "$TUN_PID" 2>/dev/null; TUN_PID=""
  return 1
}

apply_url() {
  sed -i '' "s#^WEBAPP_URL=.*#WEBAPP_URL=$URL#" .env
  sed -i '' "s#^DEV_MODE=.*#DEV_MODE=false#" .env
  curl -fs -m 15 -X POST -H "Content-Type: application/json" \
       -d "{\"url\":\"$URL\",\"key\":\"$ADMIN_KEY\"}" "http://127.0.0.1:$PORT/api/admin/url" >/dev/null 2>&1 \
    || echo "⚠️  Serverga yangi manzilni yetkazib bo'lmadi"
}

check_public() {
  DOH=""; curl --help all 2>/dev/null | grep -q -- "--doh-url" && DOH="--doh-url https://cloudflare-dns.com/dns-query"
  for i in $(seq 1 20); do
    [ "$(curl -s -m 6 -o /dev/null -w '%{http_code}' $DOH "$URL/health" 2>/dev/null)" = "200" ] && return 0
    sleep 2
  done
  return 1
}

# 3) Tunnel: ochish, uzilsa — qayta ochish
FIRST=1; WAIT=5
while kill -0 "$SRV_PID" 2>/dev/null; do
  [ -z "$FIRST" ] && echo "🔄 Tunnel qayta ochilmoqda..." || echo "🌐 Tunnel ochilmoqda..."
  if ! open_tunnel; then
    echo "❌ Tunnel ochilmadi, ${WAIT} soniyadan keyin qayta urinaman... (xabar: $(tail -1 "$LOG" | cut -c1-120))"
    sleep $WAIT; WAIT=$(( WAIT < 60 ? WAIT * 2 : 60 ))
    continue
  fi
  WAIT=5
  apply_url
  echo ""
  if check_public; then echo "✅ Tayyor! Mini App: $URL"
  else echo "⚠️  Tunnel ochildi, lekin internetdan tekshiruv o'tmadi: $URL — baribir sinab ko'ring"; fi
  if [ -n "$FIRST" ]; then
    echo "🤖 Telegram'da botga kiring va pastdagi \"Bunker\" menyu tugmasini bosing. To'xtatish: Ctrl+C"
  else
    echo "🤖 Manzil yangilandi. O'yinchilar Mini App'ni yopib, \"Bunker\" menyu tugmasi orqali qayta ochsin —"
    echo "   xonalar va o'yinlar saqlangan, hamma o'z joyiga qaytadi."
  fi
  echo ""
  FIRST=""
  # tunnel yoki server to'xtaguncha kutamiz
  while kill -0 "$SRV_PID" 2>/dev/null && kill -0 "$TUN_PID" 2>/dev/null; do sleep 3; done
  kill -0 "$SRV_PID" 2>/dev/null && echo "⚠️  Tunnel uzildi ($(date +%H:%M:%S))."
done
echo "❌ Server to'xtadi — yuqoridagi xatoni ko'ring."
exit 1
}
