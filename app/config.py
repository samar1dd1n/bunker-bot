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

# ---------- To'lov (Telegram Stars) ----------
# true — xona ochish uchun Stars bilan to'lov kerak; qo'shilish har doim bepul
PAYMENTS_ENABLED = _bool("PAYMENTS_ENABLED", True)
PASS_PRICE_STARS = int(os.getenv("PASS_PRICE_STARS", "20"))
PASS_HOURS = float(os.getenv("PASS_HOURS", "24"))
# true — har bir yangi foydalanuvchining birinchi xonasi bepul
FREE_FIRST_ROOM = _bool("FREE_FIRST_ROOM", True)
# Admin Telegram ID'lari (vergul bilan): /stats va /refund buyruqlari uchun
ADMIN_IDS = {int(x) for x in os.getenv("ADMIN_IDS", "").replace(" ", "").split(",") if x.isdigit()}
# Murojaatlar qayerga keladi: guruh ID'si (masalan -1001234567890). Bo'sh bo'lsa — ADMIN_IDS'dagi birinchi admin
SUPPORT_CHAT_ID = int(os.getenv("SUPPORT_CHAT_ID", "0").strip() or 0)
# true — to'lovdan keyin birorta ham xona ochmagan odamga bot pulni o'zi qaytaradi
AUTO_REFUND = _bool("AUTO_REFUND", True)
# Ma'lumotlar bazasi papkasi (to'lovlar saqlanadi)
DATA_DIR = os.getenv("DATA_DIR", str(__import__("pathlib").Path(__file__).resolve().parent.parent / "data"))
