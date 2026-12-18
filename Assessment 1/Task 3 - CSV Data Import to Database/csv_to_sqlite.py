import csv
import sqlite3

CSV_FILE = "users.csv"
DB_FILE = "users.db"

def main():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL
        )
    """)

    with open(CSV_FILE, newline="") as f:
        reader = csv.DictReader(f)
        rows = [(row["name"], row["email"]) for row in reader]

    before = cursor.execute("SELECT COUNT(*) FROM users").fetchone()[0]

    cursor.executemany(
        "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)", rows
    )
    conn.commit()

    after = cursor.execute("SELECT COUNT(*) FROM users").fetchone()[0]
    inserted = after - before
    skipped = len(rows) - inserted

    print(f"Records in CSV: {len(rows)}")
    print(f"Inserted: {inserted}")
    print(f"Duplicates skipped: {skipped}")
    print(f"Total users in {DB_FILE}: {after}")
    conn.close()

if __name__ == "__main__":
    main()
