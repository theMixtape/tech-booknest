import asyncio
import logging
import os

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.environ["BOT_TOKEN"]
LOG_LEVEL = os.environ.get("LOG_LEVEL", "INFO").upper()

logging.basicConfig(
    level=LOG_LEVEL,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
)
log = logging.getLogger("bot")

dp = Dispatcher()


@dp.message(CommandStart())
async def on_start(message: Message) -> None:
    await message.answer("Привіт! 👋")


@dp.message(F.text)
async def on_text(message: Message) -> None:
    await message.answer("Привіт! 👋")


async def main() -> None:
    bot = Bot(token=TOKEN)
    me = await bot.get_me()
    log.info("Запущено як @%s (id=%s)", me.username, me.id)
    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()
        log.info("Зупинено")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        pass