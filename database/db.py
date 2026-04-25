import sqlite3
import bcrypt
from utils import security
from pathlib import Path


DB_PATH = Path(__file__).resolve().parent / "database.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def create_table():
    with get_connection() as conn:
        conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE,
            password BLOB
        )
        """)


def get_user(name):
    with get_connection() as conn:
        cur = conn.execute(
            "SELECT id, password FROM users WHERE name = ?",
            (name,)
        )
        return cur.fetchone()


def create_user(name, password):
    hashed = security.hash_password(password) #bcrypt.hashpw(password.encode(), bcrypt.gensalt())

    with get_connection() as conn:
        conn.execute(
            "INSERT INTO users (name, password) VALUES (?, ?)",
            (name, hashed)
        )


def get_all_users():
    with get_connection() as conn:
        cur = conn.execute("SELECT id, name FROM users")
        return [{"id": r[0], "name": r[1]} for r in cur.fetchall()]