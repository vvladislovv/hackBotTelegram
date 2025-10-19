"""
Обработчики callback запросов
"""
from aiogram import Router, F
from aiogram.types import CallbackQuery
from aiogram.filters import Command
import logging

logger = logging.getLogger(__name__)
callback_router = Router()


@callback_router.callback_query(F.data == "confirm")
async def confirm_callback(callback: CallbackQuery):
    """Обработчик подтверждения"""
    await callback.answer("✅ Подтверждено!")
    await callback.message.edit_text("✅ Действие подтверждено")


@callback_router.callback_query(F.data == "cancel")
async def cancel_callback(callback: CallbackQuery):
    """Обработчик отмены"""
    await callback.answer("❌ Отменено")
    await callback.message.edit_text("❌ Действие отменено")


@callback_router.callback_query(F.data.startswith("settings_"))
async def settings_callback(callback: CallbackQuery):
    """Обработчик настроек"""
    setting = callback.data.split("_")[1]
    
    if setting == "notifications":
        await callback.answer("🔔 Настройки уведомлений")
        await callback.message.edit_text("🔔 Настройки уведомлений\n\nЗдесь можно настроить уведомления")
    elif setting == "language":
        await callback.answer("🌐 Настройки языка")
        await callback.message.edit_text("🌐 Настройки языка\n\nЗдесь можно изменить язык интерфейса")
    elif setting == "privacy":
        await callback.answer("🔒 Настройки приватности")
        await callback.message.edit_text("🔒 Настройки приватности\n\nЗдесь можно настроить приватность")
    elif setting == "stats":
        await callback.answer("📊 Статистика")
        await callback.message.edit_text("📊 Статистика\n\nЗдесь отображается ваша статистика")


@callback_router.callback_query(F.data.startswith("page_"))
async def pagination_callback(callback: CallbackQuery):
    """Обработчик пагинации"""
    page = int(callback.data.split("_")[1])
    await callback.answer(f"Страница {page}")
    await callback.message.edit_text(f"📄 Страница {page}")


@callback_router.callback_query()
async def unknown_callback(callback: CallbackQuery):
    """Обработчик неизвестных callback"""
    logger.warning(f"Неизвестный callback: {callback.data}")
    await callback.answer("❌ Неизвестная команда")
