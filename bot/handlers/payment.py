from aiogram import Router
from aiogram.types import Message

router = Router()


@router.message()
async def payment_webhook_stub(message: Message):
    if message.successful_payment:
        await message.answer('Оплата получена. Подписка будет продлена автоматически.')
