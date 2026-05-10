import time
from aiogram import BaseMiddleware
from aiogram.types import TelegramObject
from collections.abc import Awaitable, Callable


class RateLimitMiddleware(BaseMiddleware):
    def __init__(self, ttl: float = 0.5):
        self.ttl = ttl
        self.bucket = {}

    async def __call__(self, handler: Callable[[TelegramObject, dict], Awaitable], event: TelegramObject, data: dict):
        user = getattr(event, 'from_user', None)
        if not user:
            return await handler(event, data)
        now = time.monotonic()
        if now - self.bucket.get(user.id, 0) < self.ttl:
            return
        self.bucket[user.id] = now
        return await handler(event, data)
