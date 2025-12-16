from flask import Flask
import threading
import asyncio
from bot.telegram_bot import start_bot

app = Flask(__name__)

@app.route("/")
def home():
    return "Telegram AI Bot is Running!"

def run_bot():
    asyncio.run(start_bot())

if __name__ == "__main__":
    threading.Thread(target=run_bot).start()
    app.run(port=5000)
