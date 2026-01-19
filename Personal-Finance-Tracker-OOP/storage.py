import sqlite3

DB_NAME = "finance.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def initialize_db():
    """
    Creates the transactions table if it does not exist.
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            date TEXT NOT NULL,
            type TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def save_transaction(transaction, transaction_type):
    """
    Saves a transaction into the database.
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO transactions (amount, category, date, type)
        VALUES (?, ?, ?, ?)
    """, (
        transaction.get_amount(),
        transaction.get_category(),
        transaction.get_date(),
        transaction_type
    ))

    conn.commit()
    conn.close()
