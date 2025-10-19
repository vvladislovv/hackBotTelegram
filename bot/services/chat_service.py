"""
Сервис для работы с чатами
"""
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update
from bot.models.chat import Chat
from typing import Optional, List
import logging

logger = logging.getLogger(__name__)


class ChatService:
    """Сервис для работы с чатами"""
    
    def __init__(self, session: AsyncSession):
        self.session = session
    
    async def get_by_telegram_id(self, telegram_id: int) -> Optional[Chat]:
        """Получить чат по Telegram ID"""
        try:
            result = await self.session.execute(
                select(Chat).where(Chat.telegram_id == telegram_id)
            )
            return result.scalar_one_or_none()
        except Exception as e:
            logger.error(f"Ошибка при получении чата {telegram_id}: {e}")
            return None
    
    async def create(self, telegram_id: int, chat_type: str, title: str = None,
                    username: str = None, description: str = None,
                    invite_link: str = None, extra_data: dict = None) -> Chat:
        """Создать новый чат"""
        try:
            chat = Chat(
                telegram_id=telegram_id,
                type=chat_type,
                title=title,
                username=username,
                description=description,
                invite_link=invite_link,
                extra_data=extra_data
            )
            self.session.add(chat)
            await self.session.commit()
            await self.session.refresh(chat)
            logger.info(f"Создан чат {telegram_id}")
            return chat
        except Exception as e:
            logger.error(f"Ошибка при создании чата {telegram_id}: {e}")
            await self.session.rollback()
            raise
    
    async def update(self, telegram_id: int, **kwargs) -> Optional[Chat]:
        """Обновить данные чата"""
        try:
            result = await self.session.execute(
                update(Chat)
                .where(Chat.telegram_id == telegram_id)
                .values(**kwargs)
                .returning(Chat)
            )
            chat = result.scalar_one_or_none()
            if chat:
                await self.session.commit()
                logger.info(f"Обновлен чат {telegram_id}")
            return chat
        except Exception as e:
            logger.error(f"Ошибка при обновлении чата {telegram_id}: {e}")
            await self.session.rollback()
            return None
    
    async def get_or_create(self, telegram_id: int, chat_type: str, **kwargs) -> Chat:
        """Получить или создать чат"""
        chat = await self.get_by_telegram_id(telegram_id)
        if not chat:
            chat = await self.create(telegram_id, chat_type, **kwargs)
        return chat
    
    async def deactivate_chat(self, telegram_id: int) -> bool:
        """Деактивировать чат"""
        chat = await self.update(telegram_id, is_active=False)
        return chat is not None
    
    async def activate_chat(self, telegram_id: int) -> bool:
        """Активировать чат"""
        chat = await self.update(telegram_id, is_active=True)
        return chat is not None
