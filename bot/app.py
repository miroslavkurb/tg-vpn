import asyncio
from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.redis import RedisStorage
from redis.asyncio import Redis
from bot.configs.settings import get_settings
from bot.handlers import user, admin, payment
from bot.middlewares.rate_limit import RateLimitMiddleware
from bot.utils.logger import setup_logging


async def main() -> None:
    setup_logging()
    settings = get_settings()
    bot = Bot(settings.bot_token)
    storage = RedisStorage(Redis.from_url(settings.redis_url))
    dp = Dispatcher(storage=storage)
    dp.update.middleware(RateLimitMiddleware())

    dp.include_router(user.router)
    dp.include_router(admin.router)
    dp.include_router(payment.router)

    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())
