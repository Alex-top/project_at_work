#Обработчики кнопок
from aiogram import F
from aiogram.types import Message
import random
from services.openrouter import query_openrouter
from handlers.commands import cmd_help

async def about_bot(message: Message):
    await message.answer(
        "Умный бот с ИИ-ассистентом (OpenRouter API)\n"
        "Версия: 2.0\nДоступные модели: qwen2.5-vl-3b"
    )

async def ai_dialog(message: Message):
    await message.answer(
        "Напишите ваш вопрос ИИ (можно просто текстом).\n"
        "Пример: «Расскажи о квантовой физике»"
    )

async def show_stats(message: Message):
    await message.answer(
        f"Ваш ID: {message.from_user.id}\n"
        f"Имя: {message.from_user.full_name}\n"
        f"Юзернейм: @{message.from_user.username}"
    )

async def random_number(message: Message):
    await message.answer(f"🎯 Ваше число: {random.randint(1, 100)}")

async def handle_ai_question(message: Message):
    if message.text not in ["ℹ️ О боте", "🆘 Помощь", "📊 Статистика", "🎲 Случайное число"]:
        await message.answer("🔄 ИИ обрабатывает вопрос...")
        response = query_openrouter(message.text)
        await message.answer(f"🤖 Ответ:\n\n{response}")