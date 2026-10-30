
import sqlite3
from pathlib import Path


# Find the folder where this Python file is located.
BASE_DIR = Path(__file__).resolve().parent

# Store the database file inside the project folder.
DATABASE = BASE_DIR / "tasks.db"


def get_db_connection():
    # Connect to the SQLite database.
    connection = sqlite3.connect(DATABASE)

    # Allow us to access columns by name, e.g. task["title"].
    connection.row_factory = sqlite3.Row

    return connection


def init_db():
    # Open a connection to the database.
    connection = get_db_connection()

    # Create the tasks table if it doesn't already exist.
    connection.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT DEFAULT '',
            priority TEXT NOT NULL DEFAULT 'Medium',
            status TEXT NOT NULL DEFAULT 'Pending',
            due_date TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Save the database changes.
    connection.commit()

    # Close the connection when we're finished.
    connection.close()
