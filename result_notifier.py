import requests
import time
import asyncio
from telegram import Bot

bot_token = "7692057589:AAEVHwj5v-Qa_Z_lGcKqRqH2DLZ5rbprqyg"
chat_id = 1860714462

url = "https://coe1.annauniv.edu/home/"
check_interval = 10  # seconds

bot = Bot(token=bot_token)

async def send_telegram_message(message):
    await bot.send_message(chat_id=chat_id, text=message)

async def monitor_website():
    while True:
        try:
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                message = "✅ Site is LIVE: " + url
            else:
                message = f"🔻 Site might be down. Status code: {response.status_code}"
        except:
            message = "❌ Server not reachable. Might be down."

        # Send update to both terminal and telegram
        print(message)
        await send_telegram_message(message)

        time.sleep(check_interval)

asyncio.run(monitor_website())
