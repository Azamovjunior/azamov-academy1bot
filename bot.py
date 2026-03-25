import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from aiogram.fsm.storage.memory import MemoryStorage

from config import BOT_TOKEN, ADMIN_ID, CHANNEL_LINK
from db import add_user, approve_user, set_chat, get_chat
from ai import ask_ai

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(storage=MemoryStorage())

class Form(StatesGroup):
    name = State()
    age = State()
    phone = State()

@dp.message(F.text == "/start")
async def start(msg: Message):
    kb = ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text="📝 Ro'yxatdan o'tish")],[KeyboardButton(text="🤖 AI bilan suhbat")]], resize_keyboard=True)
    await msg.answer("Xush kelibsiz 🚀", reply_markup=kb)

@dp.message(F.text == "📝 Ro'yxatdan o'tish")
async def reg(msg: Message, state: FSMContext):
    await msg.answer("Ism:")
    await state.set_state(Form.name)

@dp.message(Form.name)
async def name(msg: Message, state: FSMContext):
    await state.update_data(name=msg.text)
    await msg.answer("Yosh:")
    await state.set_state(Form.age)

@dp.message(Form.age)
async def age(msg: Message, state: FSMContext):
    await state.update_data(age=msg.text)
    await msg.answer("Telefon:")
    await state.set_state(Form.phone)

@dp.message(Form.phone)
async def phone(msg: Message, state: FSMContext):
    data = await state.get_data()
    add_user(msg.from_user.id, data['name'], data['age'], msg.text)

    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="✅ Qabul", callback_data=f"ok_{msg.from_user.id}")],
        [InlineKeyboardButton(text="💬 Suhbat", callback_data=f"chat_{msg.from_user.id}")]
    ])

    await bot.send_message(ADMIN_ID, f"{data['name']} | {data['age']} | {msg.text}", reply_markup=kb)
    await msg.answer("Yuborildi")
    await state.clear()

@dp.callback_query(F.data.startswith("ok_"))
async def approve(call: CallbackQuery):
    user_id = int(call.data.split("_")[1])
    approve_user(user_id)

    kb = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Kanal", url=CHANNEL_LINK)]])
    await bot.send_message(user_id, "Qabul qilindingiz", reply_markup=kb)

@dp.message()
async def all_msg(msg: Message):
    reply = ask_ai(msg.text)
    await msg.answer(reply)

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
