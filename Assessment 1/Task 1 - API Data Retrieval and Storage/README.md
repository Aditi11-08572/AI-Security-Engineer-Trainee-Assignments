# Assignment 1: API Data Retrieval and Storage

A small Python program that searches the [Open Library Search API](https://openlibrary.org/dev/docs/api/search), stores the results in SQLite, and prints the saved books.

## Folder structure

```
assignment1-api-storage/
├── book_catalog/
│   ├── __init__.py
│   ├── api.py          # HTTP request and JSON parsing
│   ├── database.py     # SQLite table, insert, and select
│   ├── display.py      # Console formatting
│   └── main.py         # Command-line entry point
├── data/
│   └── books.db        # Created on the first run
├── requirements.txt
└── README.md
```

## Setup

From this folder:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

If `python` is not on your PATH, use `py -3` in the commands below as well.

## Run

```powershell
python -m book_catalog.main
```

That searches for "The Hobbit", stores up to 5 books, and prints them.

```powershell
python -m book_catalog.main --query "pride and prejudice" --limit 8
```

Optional database path:

```powershell
python -m book_catalog.main --query "dune" --database data\books.db
```

Each run replaces the rows in `books` so the table matches the latest search.

## What the program does

1. `api.py` sends a GET request with `requests` and reads `title`, `author_name`, and `first_publish_year`.
2. Missing titles are skipped. A missing author becomes `Unknown`. A missing or invalid year is stored as `NULL`.
3. `database.py` creates `data/books.db` and a `books` table, then inserts rows with parameterized `?` placeholders.
4. The same module reads the rows back with `SELECT`.
5. `display.py` prints a numbered list of title, author, and year.

Network failures, non-JSON responses, and SQLite errors are reported on stderr and the program exits with status 1.
