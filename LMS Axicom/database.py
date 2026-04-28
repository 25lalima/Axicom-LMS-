import sqlite3

def connect():
    return sqlite3.connect("library.db")

def setup():
    conn = connect()
    cur = conn.cursor()

    # USERS
    cur.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        password TEXT,
        role TEXT
    )
    """)

    # BOOKS
    cur.execute("""
    CREATE TABLE IF NOT EXISTS books(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        author TEXT,
        available INTEGER
    )
    """)

    # TRANSACTIONS (UPDATED)
    cur.execute("""
    CREATE TABLE IF NOT EXISTS transactions(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        book_id INTEGER,
        book_name TEXT,
        author TEXT,
        issue_date TEXT,
        return_date TEXT,
        actual_return TEXT,
        fine INTEGER,
        returned INTEGER
    )
    """)

    # MEMBERSHIP
    cur.execute("""
    CREATE TABLE IF NOT EXISTS membership(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        duration TEXT,
        status TEXT
    )
    """)

    # DEFAULT USERS
    cur.execute("SELECT * FROM users")
    if not cur.fetchall():
        cur.execute("INSERT INTO users VALUES (NULL,'admin','admin123','admin')")
        cur.execute("INSERT INTO users VALUES (NULL,'user','user123','user')")

    conn.commit()
    conn.close()