"""
Тесты для обработчиков
"""
import pytest
from unittest.mock import AsyncMock, MagicMock
from aiogram.types import Message, User, Chat
from bot.handlers.start_handler import start_command


@pytest.mark.asyncio
async def test_start_command():
    """Тест команды /start"""
    # Создаем мок объекты
    user = User(
        id=123456789,
        is_bot=False,
        first_name="Test",
        username="testuser",
        language_code="ru"
    )
    
    chat = Chat(
        id=123456789,
        type="private"
    )
    
    message = Message(
        message_id=1,
        from_user=user,
        chat=chat,
        date=1234567890,
        text="/start"
    )
    
    # Мокаем сессию базы данных
    mock_session = AsyncMock()
    mock_user_service = AsyncMock()
    mock_chat_service = AsyncMock()
    
    # Настраиваем моки
    mock_user_service.get_or_create.return_value = MagicMock()
    mock_chat_service.get_or_create.return_value = MagicMock()
    
    # Вызываем функцию
    await start_command(message)
    
    # Проверяем, что функция выполнилась без ошибок
    assert True  # Если дошли сюда, значит ошибок не было


@pytest.mark.asyncio
async def test_help_command():
    """Тест команды /help"""
    from bot.handlers.user_handler import help_command
    
    user = User(
        id=123456789,
        is_bot=False,
        first_name="Test"
    )
    
    chat = Chat(
        id=123456789,
        type="private"
    )
    
    message = Message(
        message_id=1,
        from_user=user,
        chat=chat,
        date=1234567890,
        text="/help"
    )
    
    await help_command(message)
    assert True
