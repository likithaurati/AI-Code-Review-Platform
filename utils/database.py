
import sqlite3

def get_connection():
    return sqlite3.connect("code_reviews.db")

def create_table():
    conn = get_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS reviews (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            language TEXT,
            code TEXT,
            review TEXT,
            review_type TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()

def save_review(language, code, review, review_type):
    conn = get_connection()

    conn.execute(
        """INSERT INTO reviews
        (language, code, review, review_type)
        VALUES (?, ?, ?, ?)""",
        (language, code, review, review_type)
    )

    conn.commit()
    conn.close()

def get_reviews():
    conn = get_connection()

    rows = conn.execute(
        "SELECT * FROM reviews ORDER BY id DESC"
    ).fetchall()

    conn.close()
    return rows
