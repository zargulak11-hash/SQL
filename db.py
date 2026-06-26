import psycopg2

db_params = {
    "dbname": "exam week3 SQL",
    "user": "postgres",
    "password": "19082011",
    "host": "localhost",        
    "port": "5432"             
}

connector = psycopg2.connect(**db_params)

cursor = connector.cursor()

def create_table():
    cursor.execute('''
create table if not exists books(
    id serial primary key,
    year int not null,
    title varchar(50) not null,
    author varchar(60) not null,
    page int not null,
    price int not null
                   );

''')
    

def add_book(title, author, year, page, price):
    cursor.execute('''
insert into books(title, author, year, page, price) values(%s, %s, %s, %s, %s)
''', (title, author, year, page, price))
    connector.commit()


def get_book_by_id(id):
    cursor.execute('select * from books where id = %s', (id,))
    data = cursor.fetchone()
    return data


def all_books():
    cursor.execute('select * from books')
    data = cursor.fetchall()
    return data

def delete(id):
    cursor.execute('delete from books where id = %s', (id,))
    connector.commit()

def update(id,new_title, new_author, new_year, new_page, new_price):
    cursor.execute('update books set title=%s, author=%s, year=%s, page=%s, price=%s where id=%s', (new_title, new_author, new_year, new_page, new_price, id))
    connector.commit()