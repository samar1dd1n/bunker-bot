import os

from dotenv import load_dotenv

load_dotenv()


def _bool(name: str, default: bool = False) -> bool:
    return os.getenv(name, str(default)).strip().lower() in ("1", "true", "yes", "on")


BOT_TOKEN = os.getenv("BOT_TOKEN", "").strip()
# Mini App ochiladigan HTTPS manzil, masalan: https://bunker.example.uz
WEBAPP_URL = os.getenv("WEBAPP_URL", "").strip().rstrip("/")
MIN_PLAYERS = int(os.getenv("MIN_PLAYERS", "4"))
MAX_PLAYERS = int(os.getenv("MAX_PLAYERS", "16"))
# Faol bo'lmagan xona necha soatdan keyin o'chiriladi
ROOM_TTL_HOURS = float(os.getenv("ROOM_TTL_HOURS", "6"))
# DEV_MODE=true bo'lsa, Telegram'siz brauzerda test qilish mumkin (?dev_user=1)
DEV_MODE = _bool("DEV_MODE")
