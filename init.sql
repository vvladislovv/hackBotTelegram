-- Инициализация базы данных HackBot
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "pg_trgm";

-- Создание схемы для бота
CREATE SCHEMA IF NOT EXISTS bot;

-- Установка прав доступа
GRANT ALL PRIVILEGES ON SCHEMA bot TO hackbot_user;
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA bot TO hackbot_user;
GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA bot TO hackbot_user;
