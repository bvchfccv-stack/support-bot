from aiogram import Bot, Dispatcher, types
from aiogram.utils import executor

TOKEN = "YOUR_BOT_TOKEN"
ADMIN_ID = 123456789

bot = Bot(token=TOKEN)
dp = Dispatcher(bot)

users_state = {}

@dp.message_handler(commands=['start'])
async def start(msg: types.Message):
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add("Поддержка", "Тест")
    await msg.answer("Меню:", reply_markup=keyboard)

@dp.message_handler(lambda m: m.text == "Поддержка")
async def support(msg: types.Message):
    users_state[msg.from_user.id] = "support"
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    kb.add("❌ Завершить диалог")
    await msg.answer("Напишите ваш вопрос:", reply_markup=kb)

@dp.message_handler(lambda m: m.text == "❌ Завершить диалог")
async def close(msg: types.Message):
    users_state[msg.from_user.id] = "main"
    await msg.answer("Диалог завершён")

@dp.message_handler()
async def all_messages(msg: types.Message):
    uid = msg.from_user.id

    if users_state.get(uid) == "support":
        await bot.send_message(ADMIN_ID, f"User {uid}: {msg.text}")
    else:
        await msg.answer("Нажмите /start")

if name == "__main__":
    executor.start_polling(dp)
  
