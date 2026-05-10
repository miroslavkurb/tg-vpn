from aiogram import Router, F
from aiogram.types import Message, CallbackQuery, BufferedInputFile
from aiogram.filters import CommandStart
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from bot.models.entities import User
from bot.keyboards.inline import main_menu
from bot.services.vpn_service import create_qr_png

router = Router()


@router.message(CommandStart())
async def start(message: Message, session: AsyncSession):
    user = await session.scalar(select(User).where(User.telegram_id == message.from_user.id))
    if not user:
        user = User(telegram_id=message.from_user.id, username=message.from_user.username)
        session.add(user)
        await session.commit()
    await message.answer('Добро пожаловать в VPN-бот.', reply_markup=main_menu())


@router.callback_query(F.data == 'cabinet')
async def cabinet(call: CallbackQuery, session: AsyncSession):
    user = await session.scalar(select(User).where(User.telegram_id == call.from_user.id))
    exp = user.expires_at.isoformat() if user and user.expires_at else 'не активна'
    await call.message.edit_text(f'Подписка: {user.status.value}\nДо: {exp}', reply_markup=main_menu())


@router.callback_query(F.data == 'renew')
async def renew(call: CallbackQuery):
    await call.message.answer('Выберите тариф: 7 / 30 / 90 / безлимит')


@router.message(F.text.startswith('vless://'))
async def qr_preview(message: Message):
    qr = create_qr_png(message.text)
    await message.answer_photo(BufferedInputFile(qr, filename='config_qr.png'))
