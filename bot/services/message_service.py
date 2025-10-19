"""
Сервис для работы с сообщениями
"""
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update, desc
from bot.models.message import Message
from bot.models.user import User
from bot.models.chat import Chat
from typing import Optional, List
import logging

logger = logging.getLogger(__name__)


class MessageService:
    """Сервис для работы с сообщениями"""
    
    def __init__(self, session: AsyncSession):
        self.session = session
    
    async def get_by_telegram_id(self, telegram_id: int) -> Optional[Message]:
        """Получить сообщение по Telegram ID"""
        try:
            result = await self.session.execute(
                select(Message).where(Message.telegram_id == telegram_id)
            )
            return result.scalar_one_or_none()
        except Exception as e:
            logger.error(f"Ошибка при получении сообщения {telegram_id}: {e}")
            return None
    
    async def create(self, telegram_id: int, user_id: str, chat_id: str,
                    text: str = None, message_type: str = "text",
                    reply_to_message_id: int = None, extra_data: dict = None) -> Message:
        """Создать новое сообщение"""
        try:
            message = Message(
                telegram_id=telegram_id,
                user_id=user_id,
                chat_id=chat_id,
                text=text,
                message_type=message_type,
                reply_to_message_id=reply_to_message_id,
                extra_data=extra_data
            )
            self.session.add(message)
            await self.session.commit()
            await self.session.refresh(message)
            logger.info(f"Создано сообщение {telegram_id}")
            return message
        except Exception as e:
            logger.error(f"Ошибка при создании сообщения {telegram_id}: {e}")
            await self.session.rollback()
            raise
    
    async def get_user_messages(self, user_id: str, limit: int = 100) -> List[Message]:
        """Получить сообщения пользователя"""
        try:
            result = await self.session.execute(
                select(Message)
                .where(Message.user_id == user_id)
                .order_by(desc(Message.created_at))
                .limit(limit)
            )
            return result.scalars().all()
        except Exception as e:
            logger.error(f"Ошибка при получении сообщений пользователя {user_id}: {e}")
            return []
    
    async def get_chat_messages(self, chat_id: str, limit: int = 100) -> List[Message]:
        """Получить сообщения чата"""
        try:
            result = await self.session.execute(
                select(Message)
                .where(Message.chat_id == chat_id)
                .order_by(desc(Message.created_at))
                .limit(limit)
            )
            return result.scalars().all()
        except Exception as e:
            logger.error(f"Ошибка при получении сообщений чата {chat_id}: {e}")
            return []
    
    async def search_messages(self, query: str, limit: int = 50) -> List[Message]:
        """Поиск сообщений по тексту"""
        try:
            result = await self.session.execute(
                select(Message)
                .where(Message.text.ilike(f"%{query}%"))
                .order_by(desc(Message.created_at))
                .limit(limit)
            )
            return result.scalars().all()
        except Exception as e:
            logger.error(f"Ошибка при поиске сообщений: {e}")
            return []
