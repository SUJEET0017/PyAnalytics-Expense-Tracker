
import sqlite3
from typing import List, Tuple, Optional

DB_NAME = "expenses.db"


def get_connection(db_name: str = DB_NAME) -> sqlite3.Connection:
    """Connect to the SQLite database and return the connection."""
    conn = sqlite3.connect(db_name)
    conn.row_factory = sqlite3.Row
    return conn


def init_db(db_name: str = DB_NAME) -> None:
    """Create the expenses table if it does not already exist."""
    with get_connection(db_name) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT NOT NULL,
                category TEXT NOT NULL,
                description TEXT NOT NULL,
                amount REAL NOT NULL,
                UNIQUE(date, category, description, amount)
            )
        """)
        conn.commit()


def add_expense(
    date: str,
    category: str,
    description: str,
    amount: float,
    db_name: str = DB_NAME,
) -> bool:
    """
    Insert a single expense using parameterised SQL.
    Returns True if inserted, False if skipped as a duplicate.
    """
    with get_connection(db_name) as conn:
        cursor = conn.execute(
            """
            INSERT OR IGNORE INTO expenses (date, category, description, amount)
            VALUES (?, ?, ?, ?)
            """,
            (date, category, description, amount),
        )
        conn.commit()
        return cursor.rowcount > 0


def get_all(db_name: str = DB_NAME) -> List[sqlite3.Row]:
    """Fetch all expenses ordered by date (newest first)."""
    with get_connection(db_name) as conn:
        cursor = conn.execute(
            "SELECT id, date, category, description, amount FROM expenses ORDER BY date DESC, id DESC"
        )
        return cursor.fetchall()


def totals_by_category(
    month: Optional[str] = None, db_name: str = DB_NAME
) -> List[Tuple[str, float]]:
    """
    Return total spending grouped by category.
    If month (YYYY-MM) is provided, filter using WHERE date LIKE ?.
    """
    with get_connection(db_name) as conn:
        if month:
            cursor = conn.execute(
                """
                SELECT category, ROUND(SUM(amount), 2) AS total
                FROM expenses
                WHERE date LIKE ?
                GROUP BY category
                ORDER BY total DESC
                """,
                (f"{month}%",),
            )
        else:
            cursor = conn.execute(
                """
                SELECT category, ROUND(SUM(amount), 2) AS total
                FROM expenses
                GROUP BY category
                ORDER BY total DESC
                """
            )
        return [(row["category"], row["total"]) for row in cursor.fetchall()]


def delete_expense(expense_id: int, db_name: str = DB_NAME) -> bool:
    """Delete an expense by ID. Returns True if a row was deleted."""
    with get_connection(db_name) as conn:
        cursor = conn.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
        conn.commit()
        return cursor.rowcount > 0