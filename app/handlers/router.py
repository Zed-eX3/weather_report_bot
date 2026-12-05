from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import Command, CommandStart

from datetime import datetime


router = Router()

 
@router.message(CommandStart())
async def command_start(message: Message):
    user_name = message.from_user.username
    await message.answer(f"Привет {user_name}, подсказать тебе погоду?")
    await message.answer("Если да, то напиши /give_me_weather")


@router.message(Command(commands=["give_me_weather"]))
async def weather(message: Message):
    hours = datetime.now().hour - 2
    if len(str(hours)) == 1:
        hours = "0" + str(hours)
    minutes = datetime.now().minute
    if len(str(minutes)) == 1:
        minutes = "0" + str(minutes)
    await message.answer(f"Сейчас {hours}:{minutes} мск")