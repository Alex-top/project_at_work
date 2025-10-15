#Клавиатуры
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

def get_main_keyboard():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="ℹ️ О боте"), KeyboardButton(text="🆘 Помощь")],
            [KeyboardButton(text="📊 Статистика"), KeyboardButton(text="🎲 Случайное число")],
            [KeyboardButton(text="🤖 Задать вопрос ИИ")]
        ],
        resize_keyboard=True
    )