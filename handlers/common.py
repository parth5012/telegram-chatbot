from aiogram import Router, types
from aiogram.filters import Command
from google import genai
from dotenv import load_dotenv
from utils.memory_class import Reference

load_dotenv()
# Create a new  instance
router = Router()
reference = Reference()

# Register handlers on the router
@router.message(Command(commands=['start']))
async def command_start_handler(message: types.Message):
    """This Handler receives the messages with /help command"""
    await message.reply('Hi \nI am your Personal Assistant')

@router.message(Command(commands=['clear']))
async def command_start_handler(message: types.Message):
    """This Handler clears the previous messages with /clear command"""
    reference.clear()
    await message.reply('I\'ve cleared all the past conversations and context.')

@router.message(Command(commands=['help']))
async def command_help_handler(message: types.Message):
    """This Handler receives the messages with /help command"""
    menu = '''Hi there,I' a Telegram Bot created By Parth!! 
            Please follow the commands given below :
            /start - to start the conversation
            /clear - to clear past conversation
            /help - to get this help menu.
            I hope this helps. :)
                        '''
    await message.reply(menu)



client = genai.Client()

@router.message()
async def echo_handler(message: types.Message):
    """This handler will echo any other text message"""
    response = client.models.generate_content(
    model="gemini-2.5-flash", contents=message.text
)
    await message.answer(response.text)