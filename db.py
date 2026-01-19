import sqlite3
from config.config import DB_PATH

def get_connection():
    """
    Create and return a SQLite database connection.
    """
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    return conn


def create_tables():
    """
    Create required tables if they do not exist.
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS receipts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            merchant TEXT,
            date TEXT,
            total REAL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            receipt_id INTEGER,
            name TEXT,
            quantity INTEGER,
            price REAL,
            FOREIGN KEY (receipt_id) REFERENCES receipts(id)
        )
    """)

    conn.commit()
    conn.close()
