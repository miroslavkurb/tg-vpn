from aiogram.utils.keyboard import InlineKeyboardBuilder


def main_menu():
    kb = InlineKeyboardBuilder()
    kb.button(text='👤 Личный кабинет', callback_data='cabinet')
    kb.button(text='💳 Продлить', callback_data='renew')
    kb.adjust(1)
    return kb.as_markup()
