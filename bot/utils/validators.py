"""
Валидаторы для бота
"""
from pydantic import BaseModel, validator
from typing import Optional
import re


class TelegramUserValidator(BaseModel):
    """Валидатор для пользователя Telegram"""
    telegram_id: int
    username: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    language_code: Optional[str] = None
    
    @validator('telegram_id')
    def validate_telegram_id(cls, v):
        if v <= 0:
            raise ValueError('Telegram ID должен быть положительным числом')
        return v
    
    @validator('username')
    def validate_username(cls, v):
        if v is not None:
            if not re.match(r'^[a-zA-Z0-9_]{5,32}$', v):
                raise ValueError('Username должен содержать только буквы, цифры и подчеркивания (5-32 символа)')
        return v
    
    @validator('language_code')
    def validate_language_code(cls, v):
        if v is not None:
            if not re.match(r'^[a-z]{2}(-[A-Z]{2})?$', v):
                raise ValueError('Код языка должен быть в формате ISO 639-1')
        return v


def validate_telegram_id(telegram_id: int) -> bool:
    """Проверить валидность Telegram ID"""
    return isinstance(telegram_id, int) and telegram_id > 0


def validate_username(username: str) -> bool:
    """Проверить валидность username"""
    if not username:
        return True
    return bool(re.match(r'^[a-zA-Z0-9_]{5,32}$', username))


def validate_message_text(text: str) -> bool:
    """Проверить валидность текста сообщения"""
    if not text:
        return False
    return len(text) <= 4096  # Максимальная длина сообщения в Telegram


def validate_file_size(file_size: int, max_size: int = 20 * 1024 * 1024) -> bool:
    """Проверить размер файла"""
    return 0 < file_size <= max_size
