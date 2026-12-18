"""Fetch books from Open Library and store them in SQLite."""

import argparse
import sys
from pathlib import Path

from book_catalog.api import BookApiError, fetch_books, validate_search
from book_catalog.database import (
    DatabaseError,
    connect,
    create_books_table,
    fetch_books as load_saved_books,
    replace_books,
)
from book_catalog.display import format_books

DEFAULT_DATABASE = Path(__file__).resolve().parent.parent / "data" / "books.db"


def build_parser():
    parser = argparse.ArgumentParser(
        description="Fetch books from Open Library and store them in SQLite."
    )
    parser.add_argument(
        "--query",
        default="The Hobbit",
        help="Search text sent to the Open Library API (default: The Hobbit).",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=5,
        help="Maximum number of books to request (default: 5).",
    )
    parser.add_argument(
        "--database",
        default=str(DEFAULT_DATABASE),
        help="Path to the SQLite database file.",
    )
    return parser


def run(query, limit, database_path):
    query = validate_search(query, limit)
    print(f"Searching Open Library for: {query}")
    books = fetch_books(query, limit=limit)
    print(f"Received {len(books)} usable book(s).")

    connection = connect(database_path)
    try:
        create_books_table(connection)
        replace_books(connection, books)
        saved_books = load_saved_books(connection)
    finally:
        connection.close()

    print(f"Saved records in {database_path}")
    print()
    print(format_books(saved_books))
    return saved_books


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        run(args.query, args.limit, args.database)
    except (ValueError, BookApiError, DatabaseError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
