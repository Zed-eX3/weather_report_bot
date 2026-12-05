from aiogram import Bot, Dispatcher
import os, asyncio
from dotenv import load_dotenv


async def main():
    load_dotenv()
    bot = Bot(token=os.getenv("BOT_TOKEN"), proxy=os.getenv("PROXY"))
    dp = Dispatcher()
    dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())