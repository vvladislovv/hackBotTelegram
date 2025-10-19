"""
Middleware для аутентификации
"""
from aiogram import BaseMiddleware
from aiogram.types import TelegramObject
from typing import Callable, Dict, Any, Awaitable
from config import config
import logging

logger = logging.getLogger(__name__)


class AuthMiddleware(BaseMiddleware):
    """Middleware для проверки прав доступа"""
    
    async def __call__(
        self,
        handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: Dict[str, Any]
    ) -> Any:
        # Получаем информацию о пользователе
        user = data.get("event_from_user")
        if not user:
            return await handler(event, data)
        
        # Проверяем, не заблокирован ли пользователь
        if hasattr(user, 'id') and user.id in config.admin_ids_list:
            data["is_admin"] = True
        else:
            data["is_admin"] = False
        
        # Добавляем информацию о пользователе в контекст
        data["user_id"] = user.id
        data["username"] = getattr(user, 'username', None)
        data["first_name"] = getattr(user, 'first_name', None)
        
        logger.info(f"Пользователь {user.id} ({getattr(user, 'username', 'без username')}) отправил сообщение")
        
        return await handler(event, data)
