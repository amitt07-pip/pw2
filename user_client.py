
# user_client.py
import os
from pyrogram import Client

API_ID = os.getenv("TELEGRAM_API_ID")
API_HASH = os.getenv("TELEGRAM_API_HASH")
PHONE = os.getenv("TELEGRAM_PHONE")

_client = None

def get_user_client():
    global _client
    if _client:
        return _client

    if not API_ID or not API_HASH or not PHONE:
        raise RuntimeError("Pyrogram credentials not set in environment")

    _client = Client(
        "escrow_user_session",
        api_id=int(API_ID),
        api_hash=API_HASH,
        phone_number=PHONE,
        in_memory=False
    )
    return _client
