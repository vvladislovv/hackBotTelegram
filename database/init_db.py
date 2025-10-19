"""
Простая инициализация базы данных без миграций
"""
import asyncio
from database.connection import engine, Base
from bot.models.user import User
from bot.models.chat import Chat
from bot.models.message import Message
import logging

logger = logging.getLogger(__name__)


async def init_database():
    """Инициализация базы данных"""
    try:
        logger.info("Создание таблиц базы данных...")
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
        logger.info("Таблицы базы данных созданы успешно")
    except Exception as e:
        logger.error(f"Ошибка при создании таблиц: {e}")
        raise


if __name__ == "__main__":
    asyncio.run(init_database())
