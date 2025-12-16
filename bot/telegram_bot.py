import asyncio
from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.filters import CommandStart

from config import TELEGRAM_BOT_TOKEN
from bot.ai import get_ai_response

bot = Bot(token=TELEGRAM_BOT_TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def start_cmd(message: Message):
    await message.answer("Hi! I am your AI assistant 🤖")

@dp.message()
async def handle_message(message: Message):
    reply = get_ai_response(message.text)
    await message.answer(reply)

async def start_bot():
    await dp.start_polling(bot)
