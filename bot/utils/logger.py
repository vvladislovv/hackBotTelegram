"""
Настройка логирования
"""
import logging
import sys
from pathlib import Path
from loguru import logger
from config import config


def setup_logging():
    """Настройка системы логирования"""
    
    # Удаляем стандартный обработчик loguru
    logger.remove()
    
    # Настройка формата логов
    if config.log_format == "json":
        log_format = "{time:YYYY-MM-DD HH:mm:ss} | {level} | {name}:{function}:{line} | {message}"
    else:
        log_format = "<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>"
    
    # Создаем директорию для логов
    log_dir = Path("logs")
    log_dir.mkdir(exist_ok=True)
    
    # Настройка логирования в файл
    logger.add(
        log_dir / "bot.log",
        format=log_format,
        level=config.log_level,
        rotation="1 day",
        retention="30 days",
        compression="zip",
        encoding="utf-8"
    )
    
    # Настройка логирования ошибок в отдельный файл
    logger.add(
        log_dir / "errors.log",
        format=log_format,
        level="ERROR",
        rotation="1 week",
        retention="90 days",
        compression="zip",
        encoding="utf-8"
    )
    
    # Настройка логирования в консоль
    logger.add(
        sys.stdout,
        format=log_format,
        level=config.log_level,
        colorize=True
    )
    
    # Настройка стандартного логирования Python
    logging.basicConfig(
        level=getattr(logging, config.log_level),
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        handlers=[
            logging.StreamHandler(sys.stdout)
        ]
    )
    
    logger.info("Система логирования настроена")
    return logger
