"""Telegram Mini App initData tekshiruvi.
https://core.telegram.org/bots/webapps#validating-data-received-via-the-mini-app
"""
import hashlib
import hmac
import json
import time
from urllib.parse import parse_qsl

MAX_AGE_SECONDS = 24 * 3600


class AuthError(Exception):
    pass


def validate_init_data(init_data: str, bot_token: str) -> dict:
    """initData imzosini tekshiradi va user ma'lumotini qaytaradi."""
    if not init_data or not bot_token:
        raise AuthError("empty")
    pairs = dict(parse_qsl(init_data, keep_blank_values=True))
    received_hash = pairs.pop("hash", None)
    if not received_hash:
        raise AuthError("no hash")

    check_string = "\n".join(f"{k}={v}" for k, v in sorted(pairs.items()))
    secret = hmac.new(b"WebAppData", bot_token.encode(), hashlib.sha256).digest()
    calc = hmac.new(secret, check_string.encode(), hashlib.sha256).hexdigest()
    if not hmac.compare_digest(calc, received_hash):
        raise AuthError("bad hash")

    auth_date = int(pairs.get("auth_date", "0"))
    if time.time() - auth_date > MAX_AGE_SECONDS:
        raise AuthError("expired")

    user = json.loads(pairs.get("user", "{}"))
    if "id" not in user:
        raise AuthError("no user")
    return {
        "id": int(user["id"]),
        "name": (user.get("first_name", "") + " " + user.get("last_name", "")).strip()
        or user.get("username")
        or f"Player {user['id']}",
        "lang": (user.get("language_code") or "uz")[:2],
        "start_param": pairs.get("start_param"),
    }
