"""
Конфигурация приложения
"""
from pydantic_settings import BaseSettings
from pydantic import Field
from typing import List, Optional
import os


class Settings(BaseSettings):
    """Настройки приложения"""
    
    # Основные настройки бота
    bot_token: str = Field(..., description="Токен Telegram бота")
    debug: bool = Field(default=False, description="Режим отладки")
    
    # База данных
    database_url: str = Field(..., description="URL подключения к PostgreSQL")
    
    # Redis
    redis_url: str = Field(default="redis://redis:6379", description="URL подключения к Redis")
    
    # Логирование
    log_level: str = Field(default="INFO", description="Уровень логирования")
    log_format: str = Field(default="json", description="Формат логов")
    
    # Webhook настройки
    webhook_url: Optional[str] = Field(default=None, description="URL для webhook")
    webhook_path: str = Field(default="/webhook", description="Путь для webhook")
    host: str = Field(default="0.0.0.0", description="Хост для webhook")
    port: int = Field(default=8080, description="Порт для webhook")
    
    # Безопасность
    secret_key: str = Field(..., description="Секретный ключ")
    admin_ids: str = Field(default="", description="ID администраторов через запятую", json_schema_extra={"format": "string"})
    
    # Настройки бота
    max_file_size: int = Field(default=20 * 1024 * 1024, description="Максимальный размер файла (20MB)")
    rate_limit: int = Field(default=30, description="Лимит запросов в минуту")
    
    @property
    def admin_ids_list(self) -> List[int]:
        """Получить список ID администраторов"""
        if not self.admin_ids:
            return []
        try:
            return [int(id.strip()) for id in self.admin_ids.split(",") if id.strip()]
        except ValueError:
            return []
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False


# Создание экземпляра настроек
settings = Settings()
