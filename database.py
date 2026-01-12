import sqlite3

connection = sqlite3.connect('users.db', check_same_thread=False)
sql = connection.cursor()

sql.execute('''
CREATE TABLE IF NOT EXISTS users (
    tg_id INTEGER PRIMARY KEY,
    name TEXT,
    phone TEXT
)
''')
connection.commit()


def check_user(tg_id):
    return sql.execute(
        'SELECT 1 FROM users WHERE tg_id=?',
        (tg_id,)
    ).fetchone() is not None


def register_user(tg_id, name, phone):
    sql.execute(
        'INSERT INTO users VALUES (?, ?, ?)',
        (tg_id, name, phone)
    )
    connection.commit()