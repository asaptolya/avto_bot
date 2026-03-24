from aiogram import Router, types, F
from aiogram.fsm.context import FSMContext

from states import PartsRequest
from config import ADMIN_ID

router = Router()


@router.message(F.text == "🔧 Подобрать запчасть")
async def start_request(message: types.Message, state: FSMContext):
    await message.answer("Введите марку автомобиля:")
    await state.set_state(PartsRequest.brand)


@router.message(PartsRequest.brand)
async def get_brand(message: types.Message, state: FSMContext):
    await state.update_data(brand=message.text)
    await message.answer("Введите модель автомобиля:")
    await state.set_state(PartsRequest.model)


@router.message(PartsRequest.model)
async def get_model(message: types.Message, state: FSMContext):
    await state.update_data(model=message.text)
    await message.answer("Введите год выпуска:")
    await state.set_state(PartsRequest.year)


@router.message(PartsRequest.year)
async def get_year(message: types.Message, state: FSMContext):
    await state.update_data(year=message.text)
    await message.answer(
        "Отправьте VIN номер или фото техпаспорта"
    )
    await state.set_state(PartsRequest.vin)


@router.message(PartsRequest.vin, F.text)
async def get_vin(message: types.Message, state: FSMContext):
    data = await state.get_data()

    text = f"""
🚗 Новая заявка

Клиент: @{message.from_user.username}
ID: {message.from_user.id}

Марка: {data['brand']}
Модель: {data['model']}
Год: {data['year']}
VIN: {message.text}
"""

    await message.bot.send_message(ADMIN_ID, text)

    await message.answer(
        "✅ Заявка отправлена.\n"
        "Менеджер скоро свяжется с вами."
    )

    await state.clear()


@router.message(PartsRequest.vin, F.photo)
async def get_photo(message: types.Message, state: FSMContext):
    data = await state.get_data()

    caption = f"""
🚗 Новая заявка

Клиент: @{message.from_user.username}
ID: {message.from_user.id}

Марка: {data['brand']}
Модель: {data['model']}
Год: {data['year']}

Фото техпаспорта ниже
"""

    await message.bot.send_photo(
        ADMIN_ID,
        message.photo[-1].file_id,
        caption=caption
    )

    await message.answer(
        "✅ Заявка отправлена.\n"
        "Менеджер скоро свяжется с вами."
    )

    await state.clear()