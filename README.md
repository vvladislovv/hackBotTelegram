# HackBot 🤖

Современный Telegram бот на Python с использованием aiogram 3.x, PostgreSQL, SQLAlchemy и Docker.

## 🚀 Особенности

- **Python 3.12** - Последняя версия Python
- **aiogram 3.x** - Современная библиотека для Telegram Bot API
- **PostgreSQL + SQLAlchemy** - Надежная база данных с ORM
- **Docker** - Полная контейнеризация
- **Pydantic** - Валидация данных
- **Alembic** - Миграции базы данных
- **Loguru** - Структурированное логирование
- **Redis** - Кеширование
- **Pytest** - Тестирование

## 📁 Структура проекта

```
HackBot/
├── bot/                    # Основной код бота
│   ├── handlers/          # Обработчики команд
│   ├── middleware/        # Middleware
│   ├── models/           # Модели базы данных
│   ├── services/         # Бизнес-логика
│   ├── keyboards/        # Клавиатуры
│   ├── utils/           # Утилиты
│   └── main.py          # Точка входа
├── config/              # Конфигурация
├── database/            # Настройки БД
├── migrations/          # Миграции Alembic
├── tests/              # Тесты
├── logs/               # Логи
├── data/               # Данные
├── docker-compose.yml  # Docker Compose
├── Dockerfile         # Docker образ
├── requirements.txt   # Python зависимости
└── README.md         # Документация
```

## 🛠 Установка и запуск

### 1. Клонирование репозитория

```bash
git clone <repository-url>
cd HackBot
```

### 2. Настройка окружения

```bash
# Копируем файл с переменными окружения
cp env.example .env

# Редактируем .env файл
nano .env
```

### 3. Настройка переменных окружения

Отредактируйте файл `.env`:

```env
# Конфигурация бота
BOT_TOKEN=your_bot_token_here
DEBUG=false

# База данных
DATABASE_URL=postgresql://hackbot_user:hackbot_password@postgres:5432/hackbot

# Redis
REDIS_URL=redis://redis:6379

# Настройки логирования
LOG_LEVEL=INFO
LOG_FORMAT=json

# Настройки безопасности
SECRET_KEY=your_secret_key_here
ADMIN_IDS=123456789,987654321
```

### 4. Запуск через Docker

```bash
# Сборка и запуск всех сервисов
docker-compose up --build

# Запуск в фоновом режиме
docker-compose up -d --build

# Просмотр логов
docker-compose logs -f bot

# Остановка
docker-compose down
```

### 5. Запуск в режиме разработки

```bash
# Установка зависимостей
pip install -r requirements.txt

# Запуск миграций
alembic upgrade head

# Запуск бота
python -m bot.main
```

## 📊 Команды бота

### Для пользователей:
- `/start` - Запуск бота
- `/help` - Справка
- `/info` - Информация о боте
- `/settings` - Настройки

### Для администраторов:
- `/admin` - Панель администратора
- `/stats` - Статистика
- `/users` - Список пользователей

## 🗄 База данных

### Миграции

```bash
# Создание новой миграции
alembic revision --autogenerate -m "Описание изменений"

# Применение миграций
alembic upgrade head

# Откат миграции
alembic downgrade -1

# Просмотр истории миграций
alembic history
```

### Модели

- **User** - Пользователи Telegram
- **Chat** - Чаты и группы
- **Message** - Сообщения

## 🧪 Тестирование

```bash
# Запуск всех тестов
pytest

# Запуск с покрытием
pytest --cov=bot

# Запуск конкретного теста
pytest tests/test_handlers.py::test_start_command
```

## 📝 Логирование

Логи сохраняются в папке `logs/`:
- `bot.log` - Общие логи
- `errors.log` - Ошибки

## 🔧 Разработка

### Форматирование кода

```bash
# Black
black .

# isort
isort .

# flake8
flake8 .
```

### Типизация

```bash
# mypy
mypy .
```

## 🐳 Docker

### Сборка образа

```bash
docker build -t hackbot .
```

### Запуск контейнера

```bash
docker run -d --name hackbot-bot \
  -e BOT_TOKEN=your_token \
  -e DATABASE_URL=postgresql://... \
  hackbot
```

## 📈 Мониторинг

- Логи в реальном времени: `docker-compose logs -f bot`
- Статистика базы данных: `/admin` → `/stats`
- Метрики Prometheus (в разработке)

## 🤝 Вклад в проект

1. Fork репозитория
2. Создайте feature branch
3. Внесите изменения
4. Добавьте тесты
5. Создайте Pull Request

## 📄 Лицензия

MIT License

## 🆘 Поддержка

Если у вас возникли вопросы или проблемы:

1. Проверьте логи: `docker-compose logs bot`
2. Убедитесь, что все переменные окружения настроены
3. Проверьте подключение к базе данных
4. Создайте Issue в репозитории

---

**HackBot** - Современный, масштабируемый и надежный Telegram бот! 🚀
