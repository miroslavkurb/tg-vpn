import datetime as dt
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from bot.models.entities import User, SubscriptionStatus


TARIFFS = {7: 199, 30: 499, 90: 1299, 99999: 4999}


async def extend_subscription(session: AsyncSession, telegram_id: int, days: int) -> User:
    user = await session.scalar(select(User).where(User.telegram_id == telegram_id))
    now = dt.datetime.utcnow()
    if not user.expires_at or user.expires_at < now:
        user.expires_at = now
    user.expires_at += dt.timedelta(days=days)
    user.status = SubscriptionStatus.active
    await session.commit()
    return user
