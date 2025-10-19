"""
Inline клавиатуры для бота
"""
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder


def get_inline_keyboard() -> InlineKeyboardMarkup:
    """Получить inline клавиатуру"""
    builder = InlineKeyboardBuilder()
    
    builder.add(InlineKeyboardButton(text="✅ Подтвердить", callback_data="confirm"))
    builder.add(InlineKeyboardButton(text="❌ Отменить", callback_data="cancel"))
    
    builder.adjust(2)
    return builder.as_markup()


def get_settings_keyboard() -> InlineKeyboardMarkup:
    """Получить клавиатуру настроек"""
    builder = InlineKeyboardBuilder()
    
    builder.add(InlineKeyboardButton(text="🔔 Уведомления", callback_data="settings_notifications"))
    builder.add(InlineKeyboardButton(text="🌐 Язык", callback_data="settings_language"))
    builder.add(InlineKeyboardButton(text="🔒 Приватность", callback_data="settings_privacy"))
    builder.add(InlineKeyboardButton(text="📊 Статистика", callback_data="settings_stats"))
    
    builder.adjust(2)
    return builder.as_markup()


def get_pagination_keyboard(page: int, total_pages: int, prefix: str = "page") -> InlineKeyboardMarkup:
    """Получить клавиатуру пагинации"""
    builder = InlineKeyboardBuilder()
    
    if page > 1:
        builder.add(InlineKeyboardButton(text="⬅️", callback_data=f"{prefix}_{page-1}"))
    
    builder.add(InlineKeyboardButton(text=f"{page}/{total_pages}", callback_data="current_page"))
    
    if page < total_pages:
        builder.add(InlineKeyboardButton(text="➡️", callback_data=f"{prefix}_{page+1}"))
    
    builder.adjust(3)
    return builder.as_markup()
