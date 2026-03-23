import sqlite3
import os

if not os.path.exists("data"):
    os.makedirs("data")

conn = sqlite3.connect("data/items.db", check_same_thread=False)
cursor = conn.cursor()

def create_tables():

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT,
        password TEXT,
        role TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS items(
        item_id TEXT,
        owner_email TEXT,
        name TEXT,
        description TEXT,
        photo TEXT,
        location TEXT,
        status TEXT
    )
    """)

    conn.commit()