# Assignment 3: CSV Data Import to Database

A small Python program that reads user records from a CSV file and imports them into a SQLite database, skipping duplicates.

## Data source

The project includes `users.csv` with `name` and `email` columns:

```csv
name,email
Aditi,aditi@gmail.com
Rahul,rahul@gmail.com
Priya,priya@gmail.com
```

## Folder structure

```
task3/
├── csv_to_sqlite.py   # CSV reader and SQLite importer
├── users.csv          # The records to import
├── users.db           # Created/updated on each run
└── README.md
```

## Setup

No third-party packages are required — only the Python standard library (`csv` and `sqlite3`).

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

## Run

From this folder:

```powershell
python csv_to_sqlite.py
```

Output:

```
Records in CSV: 3
Inserted: 0
Duplicates skipped: 3
Total users in users.db: 3
```

On a fresh database the first run reports `Inserted: 3`. Re-running the script inserts nothing because the `email` column is `UNIQUE` and rows are written with `INSERT OR IGNORE`.

## What the program does

1. `csv_to_sqlite.py` creates `users.db` with a `users` table (`id`, `name`, `email`) if it does not exist.
2. `csv.DictReader` reads each row of `users.csv`; rows are inserted with parameterized `?` placeholders.
3. `INSERT OR IGNORE` skips rows whose email already exists in the table.
4. The script prints how many records were in the CSV, how many were inserted, how many duplicates were skipped, and the total rows in the table.
