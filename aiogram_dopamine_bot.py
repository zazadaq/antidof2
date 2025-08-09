from aiogram import Bot, Dispatcher, executor, types
from apscheduler.schedulers.asyncio import AsyncIOScheduler
import asyncio
import matplotlib.pyplot as plt

# Токен бота будет передаваться через переменную окружения TELEGRAM_TOKEN
import os
TOKEN = os.getenv("TELEGRAM_TOKEN")
if not TOKEN:
    raise ValueError("No TELEGRAM_TOKEN provided in environment variables")

bot = Bot(token=TOKEN)
dp = Dispatcher(bot)
scheduler = AsyncIOScheduler()

async def get_weather(city):
    # Заглушка вместо aiohttp-запроса
    return "Погода недоступна (aiohttp отключён)"

@dp.message_handler(commands=['start', 'help'])
async def send_welcome(message: types.Message):
    await message.reply("Привет! Я помогу тебе выйти из дофаминовой ямы и СДВГ. Введи команду /schedule чтобы получить план на день.")

@dp.message_handler(commands=['schedule'])
async def schedule_plan(message: types.Message):
    text = (
        "Вот твой идеальный план дня:
"
        "9:00 — Проснуться, умыться, почистить зубы
"
        "9:30 — Лёгкий завтрак
"
        "10:00 — Работа / учеба
"
        "13:00 — Обед (здоровая пища)
"
        "14:00 — Короткая прогулка
"
        "15:00 — Работа / учеба
"
        "18:00 — Ужин
"
        "19:00 — Активности без экрана (спорт, хобби)
"
        "21:00 — Медитация или расслабление
"
        "22:00 — Сон
"
    )
    await message.reply(text)

@dp.message_handler(commands=['weather'])
async def weather(message: types.Message):
    city = message.get_args()
    if not city:
        await message.reply("Напиши команду /weather <город>")
        return
    weather_info = await get_weather(city)
    await message.reply(weather_info)

async def on_startup(_):
    scheduler.start()

if __name__ == '__main__':
    executor.start_polling(dp, on_startup=on_startup)