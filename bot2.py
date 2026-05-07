import logging
import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.filters import CommandStart

# ===== TOKEN =====
BOT_TOKEN = "8722163195:AAE5OHf_xcIlaIZiFeiYcrLCDbjURjjnGuw"

logging.basicConfig(level=logging.INFO)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(storage=MemoryStorage())

# ===== HOLATLAR =====
class Royxat(StatesGroup):
    ism = State()
    telefon = State()

# ===== /start =====
@dp.message(CommandStart())
async def start(message: types.Message, state: FSMContext):
    await state.clear()
    await state.set_state(Royxat.ism)
    await message.answer("👋 Assalomu alaykum! Ro'yxatdan o'tish uchun to'liq ism-familiyangizni kiriting:")

# ===== ISM QABUL =====
@dp.message(Royxat.ism)
async def ism_qabul(message: types.Message, state: FSMContext):
    ism = message.text.strip()
    if len(ism) < 3:
        await message.answer("⚠️ Iltimos, to'liq ism-familiyangizni kiriting:")
        return

    await state.update_data(ism=ism)
    await state.set_state(Royxat.telefon)
    await message.answer("📞 Telefon raqamingizni kiriting (masalan: +998901234567):")

# ===== TELEFON =====
@dp.message(Royxat.telefon)
async def telefon_matn(message: types.Message, state: FSMContext):
    tel = message.text.strip().replace(" ", "").replace("-", "")
    tozalangan = tel.replace("+", "")
    if not tozalangan.isdigit() or len(tozalangan) < 9:
        await message.answer("⚠️ Noto'g'ri raqam. Qaytadan kiriting (masalan: +998901234567):")
        return

    data = await state.get_data()
    ism = data.get("ism", "—")
    await state.clear()

    await message.answer(
        f"✅ Rahmat! Ro'yxatdan muvaffaqiyatli o'tdingiz!\n\n"
        f"👤 Ism: {ism}\n"
        f"📞 Telefon: {tel}\n\n"
        f"🕐 Tez orada sizga menejerlarimiz aloqaga chiqishadi."
    )

# ===== MAIN =====
async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    print("✅ Bot ishga tushdi!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
