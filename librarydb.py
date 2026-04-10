import os
import psycopg2
from datetime import datetime, timezone
from dotenv import load_dotenv

CREATE_BOOK_TABLE = (
    "CREATE TABLE IF NOT EXISTS books (id SERIAL PRIMARY KEY, name TEXT);"
)
CREATE_BORROWED_TABLE = (
    "CREATE TABLE IF NOT EXISTS borrowedbooks (book_id INTEGER, borrowed BOOLEAN, date TIMESTAMP, FOREIGN KEY(book_id) REFERENCES books(id) ON DELETE CASCADE);"
)

INSERT_BOOK_RETURN_ID = "INSERT INTO books (name) VALUES (%s) RETURNING id;"
INSERT_BORROWED = ("INSERT INTO borrowedbooks (book_id, borrowed, date) VALUES (%s, %s, %s);")

GLOBAL_NUMBER_OF_DAYS = ("SELECT COUNT(DISTINCT DATE(date)) AS days FROM borrowedbooks;")


load_dotenv()

url= os.getenv("DATABASE_URL")
def get_connection():
    return psycopg2.connect(url, sslmode="require")

def create_book(name):
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(CREATE_BOOK_TABLE)
            cursor.execute(INSERT_BOOK_RETURN_ID, (name,))
            return cursor.fetchone()[0]


def add_borrowed(book_id, borrowed, date=None):
    if date is None:
        date = datetime.now(timezone.utc)

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(CREATE_BORROWED_TABLE)
            cursor.execute(INSERT_BORROWED, (book_id, borrowed, date))

def get_books():
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute("SELECT id, name FROM books;")
            return cursor.fetchall()