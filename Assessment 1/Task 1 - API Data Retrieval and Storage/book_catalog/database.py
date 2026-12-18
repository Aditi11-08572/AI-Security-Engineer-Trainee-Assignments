"""Create the books table and read or write book records."""

import sqlite3
from pathlib import Path


class DatabaseError(Exception):
    """Raised when SQLite cannot complete a book-storage operation."""


def connect(database_path):
    """Open a SQLite connection, creating parent folders when needed."""
    path = Path(database_path)
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        connection = sqlite3.connect(path)
    except (OSError, sqlite3.Error) as exc:
        raise DatabaseError(f"Could not open the database at {path}: {exc}") from exc

    connection.row_factory = sqlite3.Row
    return connection


def create_books_table(connection):
    """Create the books table if it does not already exist."""
    try:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                publication_year INTEGER
            )
            """
        )
        connection.commit()
    except sqlite3.Error as exc:
        raise DatabaseError(f"Could not create the books table: {exc}") from exc


def replace_books(connection, books):
    """Replace the saved catalog with *books* in a single transaction."""
    rows = [
        (book["title"], book["author"], book["publication_year"])
        for book in books
    ]
    try:
        with connection:
            connection.execute("DELETE FROM books")
            connection.executemany(
                """
                INSERT INTO books (title, author, publication_year)
                VALUES (?, ?, ?)
                """,
                rows,
            )
    except (KeyError, sqlite3.Error) as exc:
        raise DatabaseError(f"Could not save books: {exc}") from exc


def fetch_books(connection):
    """Return every saved book, ordered by title."""
    try:
        cursor = connection.execute(
            """
            SELECT id, title, author, publication_year
            FROM books
            ORDER BY title COLLATE NOCASE, author COLLATE NOCASE
            """
        )
        return [dict(row) for row in cursor.fetchall()]
    except sqlite3.Error as exc:
        raise DatabaseError(f"Could not read books: {exc}") from exc
