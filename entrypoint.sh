#!/bin/bash

# Ожидание готовности PostgreSQL
echo "Ожидание готовности PostgreSQL..."
python3 -c "
import asyncio
import asyncpg
import sys

async def check_postgres():
    for i in range(30):
        try:
            conn = await asyncpg.connect('postgresql://hackbot_user:hackbot_password@postgres:5432/hackbot')
            await conn.close()
            print('PostgreSQL готов!')
            return
        except Exception as e:
            print(f'Попытка {i+1}/30: {e}')
            await asyncio.sleep(2)
    print('PostgreSQL не готов после 30 попыток')
    sys.exit(1)

asyncio.run(check_postgres())
"

# Ожидание готовности Redis
echo "Ожидание готовности Redis..."
python3 -c "
import asyncio
import redis.asyncio as redis
import sys

async def check_redis():
    for i in range(30):
        try:
            r = redis.from_url('redis://redis:6379')
            await r.ping()
            await r.aclose()
            print('Redis готов!')
            return
        except Exception as e:
            print(f'Попытка {i+1}/30: {e}')
            await asyncio.sleep(2)
    print('Redis не готов после 30 попыток')
    sys.exit(1)

asyncio.run(check_redis())
"

# Инициализация базы данных
echo "Инициализация базы данных..."
python3 -m database.init_db

# Запуск бота
echo "Запуск бота..."
python3 -m bot.main
