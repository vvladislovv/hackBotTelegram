"""
Простая система для работы с переменными окружения
"""
import os
from typing import List


class EnvConfig:
    """Простая конфигурация из переменных окружения"""
    
    def __init__(self):
        # Основные настройки бота
        self.bot_token = os.getenv("BOT_TOKEN", "")
        self.debug = os.getenv("DEBUG", "false").lower() == "true"
        
        # База данных
        self.database_url = os.getenv("DATABASE_URL", "postgresql+asyncpg://hackbot_user:hackbot_password@postgres:5432/hackbot")
        
        # Redis
        self.redis_url = os.getenv("REDIS_URL", "redis://redis:6379")
        
        # Логирование
        self.log_level = os.getenv("LOG_LEVEL", "INFO")
        self.log_format = os.getenv("LOG_FORMAT", "json")
        
        # Webhook настройки
        self.webhook_url = os.getenv("BOT_WEBHOOK_URL", "")
        self.webhook_path = os.getenv("BOT_WEBHOOK_PATH", "/webhook")
        self.host = os.getenv("BOT_HOST", "0.0.0.0")
        self.port = int(os.getenv("BOT_PORT", "8080"))
        
        # Безопасность
        self.secret_key = os.getenv("SECRET_KEY", "default_secret_key_change_in_production")
        self.admin_ids_str = os.getenv("ADMIN_IDS", "")
        
        # Настройки бота
        self.max_file_size = int(os.getenv("MAX_FILE_SIZE", str(20 * 1024 * 1024)))
        self.rate_limit = int(os.getenv("RATE_LIMIT", "30"))
    
    @property
    def admin_ids_list(self) -> List[int]:
        """Получить список ID администраторов"""
        if not self.admin_ids_str:
            return []
        try:
            return [int(id.strip()) for id in self.admin_ids_str.split(",") if id.strip()]
        except ValueError:
            return []


# Создание экземпляра конфигурации
config = EnvConfig()
