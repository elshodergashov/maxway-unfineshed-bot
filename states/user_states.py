from aiogram.fsm.state import State, StatesGroup


class UserStates(StatesGroup):
    choose_category = State()
    choose_product = State()
