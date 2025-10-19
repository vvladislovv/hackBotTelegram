"""
Обработчик команды /start
"""
from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import CommandStart
from bot.keyboards import get_main_keyboard, get_admin_keyboard
from bot.services import UserService, ChatService
from database import get_session
import logging

logger = logging.getLogger(__name__)
start_router = Router()


@start_router.message(CommandStart())
async def start_command(message: Message):
    """Обработчик команды /start"""
    try:
        # Получаем сессию базы данных
        async for session in get_session():
            user_service = UserService(session)
            chat_service = ChatService(session)
            
            # Создаем или обновляем пользователя
            user = await user_service.get_or_create(
                telegram_id=message.from_user.id,
                username=message.from_user.username,
                first_name=message.from_user.first_name,
                last_name=message.from_user.last_name,
                language_code=message.from_user.language_code,
                is_bot=message.from_user.is_bot,
                is_premium=getattr(message.from_user, 'is_premium', False)
            )
            
            # Создаем или обновляем чат
            chat = await chat_service.get_or_create(
                telegram_id=message.chat.id,
                chat_type=message.chat.type,
                title=getattr(message.chat, 'title', None),
                username=getattr(message.chat, 'username', None)
            )
            
            # Определяем клавиатуру в зависимости от прав пользователя
            if user.is_admin:
                keyboard = get_admin_keyboard()
            else:
                keyboard = get_main_keyboard()
            
            # Отправляем приветственное сообщение
            welcome_text = f"""
🎉 Добро пожаловать в HackBot!

Привет, {message.from_user.first_name}! 

Я современный Telegram бот, созданный с использованием:
• Python 3.12
• aiogram 3.x
• PostgreSQL + SQLAlchemy
• Docker
• Pydantic для валидации
• Структурированное логирование

Выберите действие из меню ниже:
            """
            
            await message.answer(welcome_text, reply_markup=keyboard)
            logger.info(f"Пользователь {message.from_user.id} запустил бота")
            break
            
    except Exception as e:
        logger.error(f"Ошибка в обработчике /start: {e}")
        await message.answer("❌ Произошла ошибка. Попробуйте позже.")
