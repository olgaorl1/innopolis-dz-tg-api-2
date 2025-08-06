import asyncio
import logging
import sys
from os import getenv
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher

load_dotenv()
BOT_TOKEN = getenv('BOT_TOKEN')

from admin import router as context_router
from ya_gpt import router as answer_router

async def main():
    dp = Dispatcher()
    bot = Bot(token=BOT_TOKEN)

    dp.include_router(context_router)
    dp.include_router(answer_router)
    await dp.start_polling(bot)

if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())






