# config.py
import os
from dotenv import load_dotenv

load_dotenv()

# Токен бота
BOT_TOKEN = os.getenv("BOT_TOKEN")

# ID чатов (ЗАМЕНИТЕ НА СВОИ!)
MODERATION_CHAT_ID = -5049878431   # Чат для модерации
MARKET_CHANNEL_ID = -1003936762396   # Канал с объявлениями
SECOND_GROUP_ID = -1003960094413     # Группа для сбора

# ID модераторов (ЗАМЕНИТЕ НА СВОИ)
MODERATOR_IDS = [1364254252]

# Ограничения
MAX_MESSAGE_LENGTH = 1000
MAX_POSTS_PER_DAY = 3
POST_COOLDOWN_HOURS = 2
FLOOD_LIMIT = 3
FLOOD_PERIOD = 60  # секунд
BLOCK_DURATION = 3600  # 1 час в секундах

# Ключевые слова для группы
GROUP_KEYWORDS = [
    "куплю", "продам", "продаю", "продал", "продают",
    "обмен", "обменяю", "обменял", "обменяют",
    "отдам", "отдаю", "отдал",
    "меняю", "менял", "сниму", "сдам", "сдаю",
    "ищу", "найду", "требуется", "нужен", "нужна"
]