import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from config import BOT_TOKEN
from database.mongo import connect_db, close_db
from handlers import start, wallet, shop, admin, referral, support

logging.basicConfig(level=logging.INFO)
async def main():
    await connect_db()
    bot = Bot(BOT_TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    dp = Dispatcher()
    for router in (start.router, wallet.router, shop.router, referral.router, support.router, admin.router):
        dp.include_router(router)
    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()
        await close_db()

if __name__ == "__main__":
    asyncio.run(main())
