"""
Клавиатуры для бота
"""
from .main_keyboard import get_main_keyboard, get_admin_keyboard
from .inline_keyboard import get_inline_keyboard

__all__ = ["get_main_keyboard", "get_admin_keyboard", "get_inline_keyboard"]
