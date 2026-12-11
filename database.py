import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "data" / "kaida.db"

def get_connection():
    DB_PATH.parent.mkdir(exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def initialise_database():
    with get_connection() as conn:
        schema = (BASE_DIR / "schema.sql").read_text()
        conn.executescript(schema)

if __name__ == "__main__":
    initialise_database()
    print("Kaida database successfully created.")