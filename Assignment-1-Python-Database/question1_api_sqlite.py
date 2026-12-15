
import requests
import sqlite3

# Configuration
API_URL = "https://openlibrary.org/search.json"
DB_NAME = "books.db"


def fetch_books():
    """Fetch book information from Open Library API."""

    params = {
        "q": "python programming",
        "limit": 10
    }

    try:
        response = requests.get(
            API_URL,
            params=params,
            timeout=15
        )

        response.raise_for_status()

        data = response.json()
        books = data.get("docs", [])

        print(f"Successfully fetched {len(books)} books.")

        return books

    except requests.RequestException as error:
        print(f"API request failed: {error}")
        return []

    except ValueError:
        print("Invalid JSON response received.")
        return []


def create_database():
    """Create SQLite database and books table."""

    with sqlite3.connect(DB_NAME) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                work_key TEXT UNIQUE NOT NULL,
                title TEXT NOT NULL,
                author TEXT,
                publication_year INTEGER
            )
        """)

    print("Database and table ready.")


def store_books(books):
    """Insert fetched books into SQLite."""

    records = []

    for book in books:
        title = book.get("title")

        if not title:
            continue

        authors = book.get("author_name", [])
        author = ", ".join(authors) if authors else "Unknown"

        year = book.get("first_publish_year")

        if not isinstance(year, int):
            year = None

        work_key = book.get("key")

        if not work_key:
            continue

        records.append((
            work_key,
            title,
            author,
            year
        ))

    with sqlite3.connect(DB_NAME) as conn:
        conn.executemany("""

            INSERT OR IGNORE INTO books
            (work_key, title, author, publication_year)
            VALUES (?, ?, ?, ?)
        """, records)

    print(f"Processed {len(records)} book records.")


def display_books():
    """Retrieve and display books from SQLite."""

    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.execute("""
            SELECT title, author, publication_year
            FROM books
            ORDER BY title
        """)

        books = cursor.fetchall()

    print("\n========== STORED BOOKS ==========")

    if not books:
        print("No books found.")
        return

    for number, book in enumerate(books, start=1):
        title, author, year = book

        print(f"\nBook {number}")
        print(f"Title: {title}")
        print(f"Author: {author}")
        print(f"Publication Year: {year or 'Unknown'}")


def main():
    create_database()

    books = fetch_books()

    if books:
        store_books(books)

    display_books()


if __name__ == "__main__":
    main()
