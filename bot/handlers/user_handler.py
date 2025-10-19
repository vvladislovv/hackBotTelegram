"""
Обработчики для обычных пользователей
"""
from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import Command
from bot.services import UserService, MessageService
from database import get_session
import logging

logger = logging.getLogger(__name__)
user_router = Router()


@user_router.message(Command("help"))
async def help_command(message: Message):
    """Обработчик команды /help"""
    help_text = """
ℹ️ Справка по боту

Доступные команды:
/start - Запуск бота
/help - Эта справка
/info - Информация о боте
/settings - Настройки

Кнопки меню:
📊 Статистика - Ваша статистика
⚙️ Настройки - Настройки бота
ℹ️ Помощь - Справка
📞 Поддержка - Связаться с поддержкой

Если у вас есть вопросы, обратитесь к администратору.
    """
    await message.answer(help_text)


@user_router.message(Command("info"))
async def info_command(message: Message):
    """Обработчик команды /info"""
    info_text = """
🤖 Информация о боте

HackBot v1.0.0
Создан с использованием современных технологий:

🐍 Python 3.12
🤖 aiogram 3.x
🗄️ PostgreSQL + SQLAlchemy
🐳 Docker
✅ Pydantic валидация
📝 Структурированное логирование

Бот готов к работе и развитию!
    """
    await message.answer(info_text)


@user_router.message(Command("settings"))
async def settings_command(message: Message):
    """Обработчик команды /settings"""
    settings_text = """
⚙️ Настройки

Ваши текущие настройки:
• Язык: Русский
• Уведомления: Включены
• Приватность: Стандартная

Для изменения настроек используйте кнопки ниже.
    """
    await message.answer(settings_text)


@user_router.message(F.text == "📊 Статистика")
async def user_stats(message: Message):
    """Статистика пользователя"""
    try:
        async for session in get_session():
            user_service = UserService(session)
            message_service = MessageService(session)
            
            # Получаем пользователя
            user = await user_service.get_by_telegram_id(message.from_user.id)
            if not user:
                await message.answer("❌ Пользователь не найден")
                return
            
            # Получаем сообщения пользователя
            user_messages = await message_service.get_user_messages(str(user.id), limit=100)
            
            stats_text = f"""
📊 Ваша статистика

👤 Профиль:
• Имя: {user.first_name or 'Не указано'}
• Username: @{user.username or 'Не указан'}
• ID: {user.telegram_id}
• Язык: {user.language_code}
• Premium: {'✅' if user.is_premium else '❌'}

📝 Активность:
• Сообщений: {len(user_messages)}
• Статус: {'✅ Активен' if user.is_active else '❌ Неактивен'}

🕒 Регистрация: {user.created_at.strftime('%d.%m.%Y %H:%M')}
            """
            
            await message.answer(stats_text)
            break
            
    except Exception as e:
        logger.error(f"Ошибка при получении статистики пользователя: {e}")
        await message.answer("❌ Ошибка при получении статистики")


@user_router.message(F.text == "ℹ️ Помощь")
async def help_button(message: Message):
    """Обработчик кнопки помощи"""
    await help_command(message)


@user_router.message(F.text == "📞 Поддержка")
async def support_button(message: Message):
    """Обработчик кнопки поддержки"""
    support_text = """
📞 Поддержка

Если у вас возникли вопросы или проблемы:

1. Проверьте раздел "ℹ️ Помощь"
2. Обратитесь к администратору
3. Опишите проблему подробно

Мы постараемся помочь вам как можно скорее!
    """
    await message.answer(support_text)


@user_router.message()
async def handle_text_message(message: Message):
    """Обработчик текстовых сообщений"""
    try:
        # Логируем сообщение
        logger.info(f"Получено сообщение от {message.from_user.id}: {message.text}")
        
        # Простой ответ на сообщение
        await message.answer("✅ Сообщение получено! Используйте меню для навигации.")
        
    except Exception as e:
        logger.error(f"Ошибка при обработке сообщения: {e}")
        await message.answer("❌ Произошла ошибка при обработке сообщения")
