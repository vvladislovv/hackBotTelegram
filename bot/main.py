"""
Главный модуль бота
"""
import asyncio
import sys
from pathlib import Path

# Добавляем корневую директорию в путь
sys.path.append(str(Path(__file__).parent.parent))

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.webhook.aiohttp_server import SimpleRequestHandler, setup_application
from aiohttp import web

from config import config
from bot.utils.logger import setup_logging
from bot.handlers import start_router, admin_router, user_router, callback_router
from bot.middleware import AuthMiddleware, LoggingMiddleware, RateLimitMiddleware
from database import get_engine
from database.base import Base

# Настройка логирования
logger = setup_logging()


async def create_tables():
    """Создание таблиц в базе данных"""
    try:
        from database.init_db import init_database
        await init_database()
    except Exception as e:
        logger.error(f"Ошибка при создании таблиц: {e}")
        raise


async def create_bot() -> Bot:
    """Создание экземпляра бота"""
    bot = Bot(
        token=config.bot_token,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML)
    )
    return bot


async def create_dispatcher() -> Dispatcher:
    """Создание диспетчера"""
    dp = Dispatcher()
    
    # Регистрация middleware
    dp.message.middleware(LoggingMiddleware())
    dp.message.middleware(AuthMiddleware())
    dp.message.middleware(RateLimitMiddleware(rate_limit=config.rate_limit))
    
    # Регистрация роутеров
    dp.include_router(start_router)
    dp.include_router(admin_router)
    dp.include_router(user_router)
    dp.include_router(callback_router)
    
    return dp


async def start_polling():
    """Запуск бота в режиме polling"""
    logger.info("Запуск бота в режиме polling...")
    
    # Создание таблиц
    await create_tables()
    
    # Создание бота и диспетчера
    bot = await create_bot()
    dp = await create_dispatcher()
    
    try:
        # Запуск бота
        await dp.start_polling(bot)
    except Exception as e:
        logger.error(f"Ошибка при запуске бота: {e}")
        raise
    finally:
        await bot.session.close()


async def start_webhook():
    """Запуск бота в режиме webhook"""
    logger.info("Запуск бота в режиме webhook...")
    
    # Создание таблиц
    await create_tables()
    
    # Создание бота и диспетчера
    bot = await create_bot()
    dp = await create_dispatcher()
    
    # Настройка webhook
    if config.webhook_url:
        await bot.set_webhook(
            url=config.webhook_url + config.webhook_path,
            secret_token=config.secret_key
        )
    
    # Создание приложения
    app = web.Application()
    
    # Настройка обработчика webhook
    webhook_requests_handler = SimpleRequestHandler(
        dispatcher=dp,
        bot=bot,
        secret_token=config.secret_key
    )
    webhook_requests_handler.register(app, path=config.webhook_path)
    
    # Настройка приложения
    setup_application(app, dp, bot=bot)
    
    # Запуск сервера
    runner = web.AppRunner(app)
    await runner.setup()
    site = web.TCPSite(runner, config.host, config.port)
    await site.start()
    
    logger.info(f"Webhook сервер запущен на {config.host}:{config.port}")
    
    try:
        # Ожидание
        await asyncio.Future()
    except Exception as e:
        logger.error(f"Ошибка в webhook сервере: {e}")
        raise
    finally:
        await runner.cleanup()
        await bot.session.close()


async def main():
    """Главная функция"""
    try:
        logger.info("Запуск HackBot...")
        logger.info(f"Режим отладки: {config.debug}")
        logger.info(f"Уровень логирования: {config.log_level}")
        
        if config.webhook_url:
            await start_webhook()
        else:
            await start_polling()
            
    except KeyboardInterrupt:
        logger.info("Получен сигнал остановки")
    except Exception as e:
        logger.error(f"Критическая ошибка: {e}")
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())
