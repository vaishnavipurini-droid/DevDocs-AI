
import sqlite3
import os

DB_PATH = os.path.join(
    os.path.dirname(__file__),
    "chat_history.db"
)


def get_connection():
    return sqlite3.connect(DB_PATH)


def initialize_database():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS chat_messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                role TEXT NOT NULL,
                content TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)


def add_message(role, content):
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO chat_messages (role, content) VALUES (?, ?)",
            (role, content)
        )


def get_history():
    with get_connection() as conn:
        rows = conn.execute("""
            SELECT role, content
            FROM chat_messages
            ORDER BY id DESC
            LIMIT 10
        """).fetchall()

    return [
        {"role": role, "content": content}
        for role, content in reversed(rows)
    ]


def clear_history():
    with get_connection() as conn:
        conn.execute("DELETE FROM chat_messages")


initialize_database()
