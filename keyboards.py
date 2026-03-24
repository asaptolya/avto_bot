from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🔧 Подобрать запчасть")],
        [KeyboardButton(text="👨‍💼 Связь с менеджером")]
    ],
    resize_keyboard=True
)