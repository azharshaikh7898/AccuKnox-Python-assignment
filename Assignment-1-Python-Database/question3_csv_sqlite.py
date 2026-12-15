
import csv
import sqlite3
import re

CSV_FILE = "users.csv"
DB_FILE = "users.db"


def create_database():
    """Create database and users table."""

    with sqlite3.connect(DB_FILE) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE
            )
        """)

    print("Database initialized successfully.")


def validate_user(name, email):
    """Validate user information."""

    if not name or not email:
        return False

    email_pattern = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"

    return bool(re.match(email_pattern, email))


def import_csv_data():
    """Read CSV and insert valid users into SQLite."""

    inserted = 0
    skipped = 0

    try:
        with open(CSV_FILE, mode="r", newline="", encoding="utf-8") as file:

            reader = csv.DictReader(file)

            if not reader.fieldnames or not {"name", "email"}.issubset(
                set(reader.fieldnames)
            ):
                raise ValueError("CSV must contain name and email columns.")

            with sqlite3.connect(DB_FILE) as conn:

                for row in reader:
                    name = (row.get("name") or "").strip()
                    email = (row.get("email") or "").strip().lower()

                    if not validate_user(name, email):
                        print(f"Invalid record skipped: {name}")
                        skipped += 1
                        continue

                    cursor = conn.execute("""
                        INSERT OR IGNORE INTO users (name, email)
                        VALUES (?, ?)
                    """, (name, email))

                    if cursor.rowcount == 1:
                        inserted += 1
                    else:
                        print(f"Duplicate email skipped: {email}")
                        skipped += 1

        print(f"\nRecords inserted: {inserted}")
        print(f"Records skipped: {skipped}")

    except FileNotFoundError:
        print(f"CSV file not found: {CSV_FILE}")

    except (OSError, csv.Error, sqlite3.Error, ValueError) as error:
        print(f"Import failed: {error}")


def display_users():
    """Retrieve and display users from database."""

    with sqlite3.connect(DB_FILE) as conn:

        cursor = conn.execute("""
            SELECT id, name, email
            FROM users
            ORDER BY id
        """)

        users = cursor.fetchall()

    print("\n========== REGISTERED USERS ==========")

    for user in users:
        print(f"ID: {user[0]}")
        print(f"Name: {user[1]}")
        print(f"Email: {user[2]}")
        print("---------------------------------")


def main():
    create_database()
    import_csv_data()
    display_users()


if __name__ == "__main__":
    main()
