from aiogram.fsm.state import State, StatesGroup


class Book(StatesGroup):
    title = State()
    year = State()
    author = State()
    page = State()
    price = State()


class Bookupdate(StatesGroup):
    title = State()
    year = State()
    author = State()
    page = State()
    price = State()