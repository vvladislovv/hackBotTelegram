"""
Middleware для логирования
"""
from aiogram import BaseMiddleware
from aiogram.types import TelegramObject, Message
from typing import Callable, Dict, Any, Awaitable
import logging
import time
from datetime import datetime

logger = logging.getLogger(__name__)


class LoggingMiddleware(BaseMiddleware):
    """Middleware для логирования всех событий"""
    
    async def __call__(
        self,
        handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: Dict[str, Any]
    ) -> Any:
        start_time = time.time()
        
        # Логируем входящее событие
        if isinstance(event, Message):
            logger.info(
                f"Получено сообщение от {event.from_user.id}: "
                f"{event.text[:100] if event.text else 'медиа-сообщение'}"
            )
        
        try:
            # Выполняем обработчик
            result = await handler(event, data)
            
            # Логируем успешное выполнение
            execution_time = time.time() - start_time
            logger.info(f"Обработчик выполнен за {execution_time:.3f}с")
            
            return result
            
        except Exception as e:
            # Логируем ошибку
            execution_time = time.time() - start_time
            logger.error(f"Ошибка в обработчике за {execution_time:.3f}с: {e}")
            raise
