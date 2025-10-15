#Обработчики команд
from aiogram import F
from aiogram.types import Message
from aiogram.filters import Command
from keyboards.main_menu import get_main_keyboard
from services.openrouter import query_openrouter

async def cmd_start(message: Message):
    await message.answer(
        "Привет! Я умный бот с интеграцией ИИ.\nВыбери действие или напиши /help",
        reply_markup=get_main_keyboard()
    )

async def cmd_help(message: Message):
    await message.answer(
        "Доступные команды:\n"
        "/start - перезапустить бота\n"
        "/help - эта справка\n"
        "/ai <вопрос> - задать вопрос ИИ\n\n"
        "Кнопки:\n🤖 Задать вопрос ИИ - диалог с ИИ"
    )

async def cmd_ai(message: Message):
    prompt = message.text.split(maxsplit=1)[1] if len(message.text.split()) > 1 else None
    if not prompt:
        await message.answer("Напишите вопрос после команды /ai")
        return
    
    await message.answer("🔄 ИИ думает...")
    response = query_openrouter(prompt)
    await message.answer(f"🤖 Ответ ИИ:\n\n{response}")