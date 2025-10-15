#Точка входа
import logging
from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from config import Config
from handlers import commands, callbacks
from handlers.states import Form


logging.basicConfig(level=logging.INFO)

bot = Bot(token=Config.TOKEN)
dp = Dispatcher()

# Регистрация обработчиков
dp.message.register(commands.cmd_start, Command("start"))
dp.message.register(commands.cmd_help, Command("help"))
dp.message.register(commands.cmd_ai, Command("ai"))

dp.message.register(callbacks.about_bot, F.text == "ℹ️ О боте")
dp.message.register(callbacks.ai_dialog, F.text == "🤖 Задать вопрос ИИ")
dp.message.register(callbacks.show_stats, F.text == "📊 Статистика")
dp.message.register(callbacks.random_number, F.text == "🎲 Случайное число")
dp.message.register(callbacks.handle_ai_question, F.text & ~F.command)

# Добавляем обработчик с состоянием
@dp.message(Form.waiting_for_question)
async def process_question(message: Message, state: FSMContext):
    await message.answer("Спасибо за вопрос! Хотите оставить отзыв?")
    await state.set_state(Form.waiting_for_feedback)

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())