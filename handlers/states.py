#добавляем FSM (опрос, регистрация....)
from aiogram.fsm.state import State, StatesGroup

class Form(StatesGroup):
    waiting_for_question = State()
    waiting_for_feedback = State()