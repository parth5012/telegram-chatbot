from aiogram import Router, types
from aiogram.filters import Command
from google import genai
from dotenv import load_dotenv

load_dotenv()
# 1. Create a new Router instance
router = Router()

# 2. Register handlers on the router, not the dispatcher
@router.message(Command(commands=['start', 'help']))
async def command_start_handler(message: types.Message):
    """This Handler receives the messages with /start or /help command"""
    await message.reply('Hi \nI am your Personal Assistant')

client = genai.Client()

@router.message()
async def echo_handler(message: types.Message):
    """This handler will echo any other text message"""
    response = client.models.generate_content(
    model="gemini-2.5-flash", contents=message.text
)
    await message.answer(response.text)