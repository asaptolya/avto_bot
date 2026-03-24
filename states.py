from aiogram.fsm.state import StatesGroup, State

class PartsRequest(StatesGroup):
    brand = State()
    model = State()
    year = State()
    vin = State()