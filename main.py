import asyncio
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram import Bot,Dispatcher,types,F
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from states import Book,Bookupdate
from db import create_table,add_book,get_book_by_id,delete,update, all_books

TOKEN='8937512855:AAH-gG5WRD4beu0b_MGRPOliNJTKddQRgkI'

bot = Bot(token=TOKEN)

dp = Dispatcher()


btn1 = KeyboardButton(text='/Add_book')
btn2 = KeyboardButton(text='/All_books')

keyboards = ReplyKeyboardMarkup(
    keyboard=[
        [btn1], [btn2]
    ],
    resize_keyboard=True
)



@dp.message(Command('start'))
async def start_message(message:types.Message):
    print(message.from_user.username)
    await message.answer('Bot started:',reply_markup=keyboards)



@dp.callback_query(F.data.startswith('delete'))
async def batton1(callback:types.CallbackQuery):
    id = callback.data.split('_')[1]
    delete(id)
    await callback.message.answer('Book deleted!')


@dp.callback_query(F.data.startswith('update'))
async def update_pr(callback:types.CallbackQuery,state:FSMContext):
    id = callback.data.split('_')[1]
    await state.update_data(id=id)
    await callback.message.answer('Enter new title for book:')
    await state.set_state(Bookupdate.title)


@dp.message(Bookupdate.title)
async def get_title(message:types.Message,state:FSMContext):
    await state.update_data(title = message.text)
    await message.answer('Enter new author for book:')
    await state.set_state(Bookupdate.author)


@dp.message(Bookupdate.author)
async def get_author(message:types.Message,state:FSMContext):
    await state.update_data(author = message.text)
    await message.answer('Enter new year for book:')
    await state.set_state(Bookupdate.year)

@dp.message(Bookupdate.year)
async def get_year(message:types.Message,state:FSMContext):
    await state.update_data(year = message.text)
    await message.answer('Enter new page for book:')
    await state.set_state(Bookupdate.page)

@dp.message(Bookupdate.page)
async def get_page(message:types.Message,state:FSMContext):
    await state.update_data(page = message.text)
    await message.answer('Enter new price for book:')
    await state.set_state(Bookupdate.price)

@dp.message(Bookupdate.price)
async def get_price(message:types.Message,state:FSMContext):
    await state.update_data(price = message.text)
    data = await state.get_data()

    update(data['id'],data['title'],data['author'],data['year'],data['page'],data['price'])

    await message.answer('Book updated successfully!')
    await state.clear()
    await message.answer('Main keyboard:',reply_markup = keyboards)


@dp.message(Command('All_books'))
async def all_book2(message:types.Message):
    data = all_books()
    if data:
        for book in data:
            del_data = f'delete_{book[0]}'
            up_data = f'update_{book[0]}'
            button1 = InlineKeyboardButton(text='delete',callback_data=del_data)
            button2 = InlineKeyboardButton(text='update',callback_data=up_data)
            button3 = InlineKeyboardButton(text='get_book_by_id',callback_data=up_data)

            buttons = InlineKeyboardMarkup(
        inline_keyboard=[[button1,button2], [button3]]
    )
            await message.answer(f'Year: {book[1]} \nTitle : {book[2]}\nAuthor : {book[3]} \nPage : {book[4]} \nPrice : {book[5]}',reply_markup=buttons)
        return
    await message.answer('No one book now!')



@dp.callback_query(F.data.startswith('get_book_by_id'))
async def batton1(callback:types.CallbackQuery):
    id = callback.data.split('_')[1]
    data = get_book_by_id()
    for book in data:
        await callback.message.answer(f'Year: {book[1]} \nTitle : {book[2]}\nAuthor : {book[3]} \nPage : {book[4]} \nPrice : {book[5]}',reply_markup=buttons)


@dp.message(Command('Add_book'))
async def add_book2(message:types.Message ,state:FSMContext):
    await message.answer('Enter name of book:',reply_markup=keyboards)
    await state.set_state(Book.title)



@dp.message(Book.title)
async def get_title(message:types.Message ,state:FSMContext):
    await state.update_data(title=message.text)
    await message.answer('Enter author of book:')
    await state.set_state(Book.author)


@dp.message(Book.author)
async def get_author(message:types.Message ,state:FSMContext):
    await state.update_data(author=message.text)
    await message.answer('Enter year of book:')
    await state.set_state(Book.year)

@dp.message(Book.year)
async def get_year(message:types.Message ,state:FSMContext):
    await state.update_data(year=message.text)
    await message.answer('Enter page of book:')
    await state.set_state(Book.page)

@dp.message(Book.page)
async def get_page(message:types.Message ,state:FSMContext):
    await state.update_data(page=message.text)
    await message.answer('Enter price of book:')
    await state.set_state(Book.price)

@dp.message(Book.price)
async def get_price(message:types.Message ,state:FSMContext):
    await state.update_data(price=message.text)
    data = await state.get_data()

    add_book(data['title'],data['author'],data['year'],data['page'],data['price'])



    await message.answer(f'Book added successfully!')
    await state.clear()
    await message.answer('Main keyboard:',reply_markup = keyboards)





async def main():
    create_table()
    await dp.start_polling(bot)

if __name__=='__main__':
    asyncio.run(main())












