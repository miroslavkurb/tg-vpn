from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from bot.configs.settings import get_settings
from bot.models.entities import User, Payment

router = Router()


@router.message(Command('admin_stats'))
async def admin_stats(message: Message, session: AsyncSession):
    if message.from_user.id not in get_settings().admin_id_list:
        return await message.answer('Нет доступа')
    users = await session.scalar(select(func.count(User.id)))
    paid = await session.scalar(select(func.count(Payment.id)).where(Payment.status == 'paid'))
    await message.answer(f'Пользователей: {users}\nОплат: {paid}')
