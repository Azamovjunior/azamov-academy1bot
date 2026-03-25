import os

BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = os.getenv("ADMIN_ID")
CHANNEL_LINK = os.getenv("CHANNEL_LINK")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN topilmadi!")

if not ADMIN_ID:
    raise ValueError("ADMIN_ID topilmadi!")
else:
    ADMIN_ID = int(ADMIN_ID)
