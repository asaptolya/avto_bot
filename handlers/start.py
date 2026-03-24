from aiogram import Router, types, F
from keyboards import main_menu
from config import MANAGER_USERNAME

router = Router()


@router.message(F.text == "/start")
async def start(message: types.Message):
    await message.answer(
        "🚗 Добро пожаловать в магазин автозапчастей\n\n"
        "Выберите действие:",
        reply_markup=main_menu
    )


@router.message(F.text == "👨‍💼 Связь с менеджером")
async def manager_contact(message: types.Message):
    await message.answer(
        f"Связаться с менеджером:\n@{MANAGER_USERNAME}"
    )