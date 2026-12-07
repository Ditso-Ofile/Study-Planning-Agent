"""SQLite connection helper and schema setup."""

import sqlite3
from pathlib import Path

SCHEMA_FILE = Path(__file__).resolve().parents[1] / "db" / "schema.sql"


def connect(database_path):
    """Open a connection with foreign-key enforcement enabled."""
    connection = sqlite3.connect(database_path)
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def initialize_database(database_path):
    connection = connect(database_path)
    connection.executescript(SCHEMA_FILE.read_text(encoding="utf-8"))
    connection.commit()
    connection.close()
