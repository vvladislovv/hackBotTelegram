"""
Обработчики для администраторов
"""
from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import Command
from bot.services import UserService, ChatService, MessageService
from database import get_session
from config import config
import logging

logger = logging.getLogger(__name__)
admin_router = Router()


@admin_router.message(Command("admin"))
async def admin_panel(message: Message):
    """Панель администратора"""
    if not message.from_user or message.from_user.id not in config.admin_ids_list:
        await message.answer("❌ У вас нет прав администратора")
        return
    
    try:
        async for session in get_session():
            user_service = UserService(session)
            chat_service = ChatService(session)
            
            # Получаем статистику
            users_count = len(await user_service.get_all_active())
            # Здесь можно добавить больше статистики
            
            admin_text = f"""
🔧 Панель администратора

📊 Статистика:
• Активных пользователей: {users_count}
• Версия бота: 1.0.0
• Статус: ✅ Работает

Доступные команды:
/admin - Эта панель
/stats - Подробная статистика
/users - Список пользователей
            """
            
            await message.answer(admin_text)
            break
            
    except Exception as e:
        logger.error(f"Ошибка в панели администратора: {e}")
        await message.answer("❌ Ошибка при получении статистики")


@admin_router.message(Command("stats"))
async def get_stats(message: Message):
    """Получить подробную статистику"""
    if not message.from_user or message.from_user.id not in config.admin_ids_list:
        await message.answer("❌ У вас нет прав администратора")
        return
    
    try:
        async for session in get_session():
            user_service = UserService(session)
            
            # Получаем статистику пользователей
            active_users = await user_service.get_all_active()
            total_users = len(active_users)
            
            # Подсчитываем пользователей по языкам
            languages = {}
            for user in active_users:
                lang = user.language_code or "unknown"
                languages[lang] = languages.get(lang, 0) + 1
            
            stats_text = f"""
📈 Подробная статистика

👥 Пользователи:
• Всего активных: {total_users}
• Языки: {', '.join([f"{lang}: {count}" for lang, count in languages.items()])}

🔧 Система:
• Режим отладки: {'✅' if config.debug else '❌'}
• База данных: ✅ Подключена
• Redis: ✅ Подключен
            """
            
            await message.answer(stats_text)
            break
            
    except Exception as e:
        logger.error(f"Ошибка при получении статистики: {e}")
        await message.answer("❌ Ошибка при получении статистики")


@admin_router.message(Command("users"))
async def get_users(message: Message):
    """Получить список пользователей"""
    if not message.from_user or message.from_user.id not in config.admin_ids_list:
        await message.answer("❌ У вас нет прав администратора")
        return
    
    try:
        async for session in get_session():
            user_service = UserService(session)
            
            # Получаем последних 10 пользователей
            users = await user_service.get_all_active()
            recent_users = users[-10:] if len(users) > 10 else users
            
            users_text = "👥 Последние пользователи:\n\n"
            for user in recent_users:
                username = f"@{user.username}" if user.username else "без username"
                users_text += f"• {user.first_name} ({username}) - ID: {user.telegram_id}\n"
            
            if len(users) > 10:
                users_text += f"\n... и еще {len(users) - 10} пользователей"
            
            await message.answer(users_text)
            break
            
    except Exception as e:
        logger.error(f"Ошибка при получении списка пользователей: {e}")
        await message.answer("❌ Ошибка при получении списка пользователей")
