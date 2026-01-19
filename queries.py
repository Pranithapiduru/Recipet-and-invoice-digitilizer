import pandas as pd
from database.db import get_connection

# -----------------------------
# INSERT OPERATIONS
# -----------------------------

def insert_receipt(merchant, date, total):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO receipts (merchant, date, total) VALUES (?, ?, ?)",
        (merchant, date, total)
    )

    receipt_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return receipt_id


def insert_items(receipt_id, items):
    conn = get_connection()
    cursor = conn.cursor()

    for item in items:
        cursor.execute(
            "INSERT INTO items (receipt_id, name, quantity, price) VALUES (?, ?, ?, ?)",
            (receipt_id, item["name"], item["quantity"], item["price"])
        )

    conn.commit()
    conn.close()

# -----------------------------
# FETCH OPERATIONS
# -----------------------------

def fetch_receipts():
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM receipts", conn)
    conn.close()
    return df


def fetch_items(receipt_id):
    conn = get_connection()
    df = pd.read_sql(
        "SELECT name, quantity, price FROM items WHERE receipt_id = ?",
        conn,
        params=(receipt_id,)
    )
    conn.close()
    return df
def insert_items(receipt_id, items):
    if not items:
        return

    conn = get_connection()
    cursor = conn.cursor()

    for item in items:
        cursor.execute(
            """
            INSERT INTO items (receipt_id, name, quantity, price)
            VALUES (?, ?, ?, ?)
            """,
            (
                receipt_id,
                item["name"],
                item["quantity"],
                item["price"]
            )
        )

    conn.commit()
    conn.close()
