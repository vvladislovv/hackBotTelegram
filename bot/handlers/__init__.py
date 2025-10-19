"""
Обработчики команд бота
"""
from .start_handler import start_router
from .admin_handler import admin_router
from .user_handler import user_router
from .callback_handler import callback_router

__all__ = ["start_router", "admin_router", "user_router", "callback_router"]
