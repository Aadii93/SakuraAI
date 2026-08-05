import sqlite3

DB_NAME = "sakura.db"


def get_connection():

    conn = sqlite3.connect(
    DB_NAME,
    timeout=30,
)

    conn.row_factory = sqlite3.Row

    conn.execute("PRAGMA foreign_keys = ON")
    conn.execute("PRAGMA journal_mode=WAL")

    return conn


def initialize_database():

    conn = get_connection()
    cursor = conn.cursor()

    # ===========================
    # USERS TABLE
    # ===========================

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (

        user_id INTEGER PRIMARY KEY,

        username TEXT,

        first_name TEXT,

        last_name TEXT,

        name TEXT,

        favourite_anime TEXT,

        favourite_color TEXT,

        goal TEXT,

        language TEXT DEFAULT 'hinglish',

        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # ===========================
    # CHATS TABLE
    # ===========================

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS chats (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        user_id INTEGER NOT NULL,

        role TEXT NOT NULL,

        message TEXT NOT NULL,

        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

        FOREIGN KEY(user_id)
        REFERENCES users(user_id)
        ON DELETE CASCADE
    )
    """)

    conn.commit()
    conn.close()


initialize_database()