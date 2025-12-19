
# escrow_bot.py
import os
import asyncio
from telegram.ext import ApplicationBuilder
from user_client import get_user_client

BOT_TOKEN = os.getenv("ESCROW_BOT_TOKEN")

async def main():
    user_client = get_user_client()
    await user_client.start()

    app = ApplicationBuilder().token(BOT_TOKEN).build()
    print("Escrow bot and user client running")
    await app.run_polling()

if __name__ == "__main__":
    asyncio.run(main())
