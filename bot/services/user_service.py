"""
Сервис для работы с пользователями
"""
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update
from bot.models.user import User
from typing import Optional, List
import logging

logger = logging.getLogger(__name__)


class UserService:
    """Сервис для работы с пользователями"""
    
    def __init__(self, session: AsyncSession):
        self.session = session
    
    async def get_by_telegram_id(self, telegram_id: int) -> Optional[User]:
        """Получить пользователя по Telegram ID"""
        try:
            result = await self.session.execute(
                select(User).where(User.telegram_id == telegram_id)
            )
            return result.scalar_one_or_none()
        except Exception as e:
            logger.error(f"Ошибка при получении пользователя {telegram_id}: {e}")
            return None
    
    async def create(self, telegram_id: int, username: str = None, 
                    first_name: str = None, last_name: str = None,
                    language_code: str = "ru", is_bot: bool = False,
                    is_premium: bool = False, extra_data: dict = None) -> User:
        """Создать нового пользователя"""
        try:
            user = User(
                telegram_id=telegram_id,
                username=username,
                first_name=first_name,
                last_name=last_name,
                language_code=language_code,
                is_bot=is_bot,
                is_premium=is_premium,
                extra_data=extra_data
            )
            self.session.add(user)
            await self.session.commit()
            await self.session.refresh(user)
            logger.info(f"Создан пользователь {telegram_id}")
            return user
        except Exception as e:
            logger.error(f"Ошибка при создании пользователя {telegram_id}: {e}")
            await self.session.rollback()
            raise
    
    async def update(self, telegram_id: int, **kwargs) -> Optional[User]:
        """Обновить данные пользователя"""
        try:
            result = await self.session.execute(
                update(User)
                .where(User.telegram_id == telegram_id)
                .values(**kwargs)
                .returning(User)
            )
            user = result.scalar_one_or_none()
            if user:
                await self.session.commit()
                logger.info(f"Обновлен пользователь {telegram_id}")
            return user
        except Exception as e:
            logger.error(f"Ошибка при обновлении пользователя {telegram_id}: {e}")
            await self.session.rollback()
            return None
    
    async def get_or_create(self, telegram_id: int, **kwargs) -> User:
        """Получить или создать пользователя"""
        user = await self.get_by_telegram_id(telegram_id)
        if not user:
            user = await self.create(telegram_id, **kwargs)
        return user
    
    async def block_user(self, telegram_id: int) -> bool:
        """Заблокировать пользователя"""
        user = await self.update(telegram_id, is_blocked=True)
        return user is not None
    
    async def unblock_user(self, telegram_id: int) -> bool:
        """Разблокировать пользователя"""
        user = await self.update(telegram_id, is_blocked=False)
        return user is not None
    
    async def get_all_active(self) -> List[User]:
        """Получить всех активных пользователей"""
        try:
            result = await self.session.execute(
                select(User).where(User.is_active == True, User.is_blocked == False)
            )
            return result.scalars().all()
        except Exception as e:
            logger.error(f"Ошибка при получении активных пользователей: {e}")
            return []
