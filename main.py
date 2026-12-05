from aiogram import Bot, Dispatcher
import os, asyncio
from dotenv import load_dotenv
from app.handlers.router import router
from aiogram.client.session.aiohttp import AiohttpSession


async def main():
    load_dotenv()
    session = AiohttpSession(proxy=os.getenv("PROXY"))
    bot = Bot(token=os.getenv("BOT_TOKEN"), session=session)
    dp = Dispatcher()
    dp.include_router(router)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())