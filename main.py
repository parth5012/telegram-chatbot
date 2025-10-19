import logging
from aiogram import Bot, Dispatcher, types, Router
from aiogram.filters import Command
from dotenv import load_dotenv
import os
import asyncio
from handlers import common
#  Configure logging
logging.basicConfig(level=logging.INFO)

# loading env variables
load_dotenv()

# Initialise bot and dispatcher with router

# # handling initialisation of bot


# @router.message(Command(commands=['start', 'help']))
# async def command_start_handler(message: types.Message):
#     '''This Handler receives the messages with /start or /help command'''
#     await message.reply('Hi \n I am your Personal Assistant')


async def main():
    bot = Bot(token=os.getenv("TELEGRAM_BOT_TOKEN"))
    dp = Dispatcher()
    dp.include_router(common.router)
    await dp.start_polling(bot,skip_updates=False)

if __name__ == '__main__':
    asyncio.run(main())
