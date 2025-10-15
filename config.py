#Настройки и токены
from dotenv import load_dotenv
import os

load_dotenv()

class Config:
    TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
    OPENROUTER_API_KEY = os.getenv('OPENROUTER_API_KEY')
    
    if not TOKEN or not OPENROUTER_API_KEY:
        raise ValueError("Не найдены необходимые переменные окружения!")