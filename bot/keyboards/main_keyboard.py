"""
Основные клавиатуры бота
"""
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove
from aiogram.utils.keyboard import ReplyKeyboardBuilder


def get_main_keyboard() -> ReplyKeyboardMarkup:
    """Получить основную клавиатуру"""
    builder = ReplyKeyboardBuilder()
    
    builder.add(KeyboardButton(text="📊 Статистика"))
    builder.add(KeyboardButton(text="⚙️ Настройки"))
    builder.add(KeyboardButton(text="ℹ️ Помощь"))
    builder.add(KeyboardButton(text="📞 Поддержка"))
    
    builder.adjust(2)
    return builder.as_markup(resize_keyboard=True)


def get_admin_keyboard() -> ReplyKeyboardMarkup:
    """Получить клавиатуру администратора"""
    builder = ReplyKeyboardBuilder()
    
    builder.add(KeyboardButton(text="👥 Пользователи"))
    builder.add(KeyboardButton(text="📈 Аналитика"))
    builder.add(KeyboardButton(text="🔧 Управление"))
    builder.add(KeyboardButton(text="📊 Статистика"))
    builder.add(KeyboardButton(text="⚙️ Настройки"))
    builder.add(KeyboardButton(text="ℹ️ Помощь"))
    
    builder.adjust(2)
    return builder.as_markup(resize_keyboard=True)


def get_remove_keyboard() -> ReplyKeyboardRemove:
    """Убрать клавиатуру"""
    return ReplyKeyboardRemove()
