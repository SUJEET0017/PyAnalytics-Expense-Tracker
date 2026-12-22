import csv
import os
from dataclasses import dataclass
from typing import List, Tuple, Optional

import db


@dataclass
class Expense:
    """Represents a single expense record."""
    date: str
    category: str
    description: str
    amount: float
    id: Optional[int] = None


class ExpenseTracker:
    """Manages expenses using the SQLite database."""

    REQUIRED_COLUMNS = {"date", "category", "description", "amount"}

    def __init__(self, db_name: str = db.DB_NAME) -> None:
        self.db_name = db_name
        db.init_db(self.db_name)

    def add_expense(
        self, date: str, category: str, description: str, amount: float
    ) -> bool:
        """Validate and add a single expense to the database."""
        date = date.strip()
        category = category.strip().title()
        description = description.strip()

        if not date or not category or not description:
            raise ValueError("Date, category, and description cannot be empty.")

        try:
            amount_val = float(amount)
        except (ValueError, TypeError):
            raise ValueError(f"Invalid amount '{amount}'. Must be a number.")

        if amount_val <= 0:
            raise ValueError("Amount must be greater than zero.")

        return db.add_expense(date, category, description, amount_val, self.db_name)

    def get_all(self) -> List[Expense]:
        """Return all expenses from the database as Expense objects."""
        rows = db.get_all(self.db_name)
        return [
            Expense(
                id=row["id"],
                date=row["date"],
                category=row["category"],
                description=row["description"],
                amount=row["amount"],
            )
            for row in rows
        ]

    def totals_by_category(self, month: Optional[str] = None) -> List[Tuple[str, float]]:
        """Return total spending per category, optionally filtered by YYYY-MM."""
        return db.totals_by_category(month=month, db_name=self.db_name)

    def delete_expense(self, expense_id: int) -> bool:
        """Delete an expense by its ID."""
        return db.delete_expense(expense_id, self.db_name)

    def import_csv(self, path: str) -> Tuple[int, int, int]:
        """
        Import expenses from a CSV file into SQLite, reusing cleaning logic.
        Returns a tuple: (inserted_count, duplicate_count, skipped_invalid_count).
        """
        if not os.path.exists(path):
            raise FileNotFoundError(f"File not found: '{path}'")

        inserted = 0
        duplicates = 0
        skipped_invalid = 0

        with open(path, mode="r", encoding="utf-8", newline="") as file:
            reader = csv.DictReader(file)

            if not reader.fieldnames:
                raise ValueError("CSV file is empty or missing a header row.")

            # Clean header names (strip spaces & lowercase)
            headers = {h.strip().lower() for h in reader.fieldnames if h}
            missing = self.REQUIRED_COLUMNS - headers
            if missing:
                raise ValueError(
                    f"CSV is missing required columns: {', '.join(sorted(missing))}"
                )

            for row in reader:
                # Normalize keys to lowercase/stripped
                clean_row = {
                    k.strip().lower(): (v.strip() if v else "")
                    for k, v in row.items()
                    if k
                }

                try:
                    date = clean_row.get("date", "")
                    category = clean_row.get("category", "")
                    description = clean_row.get("description", "")
                    raw_amount = clean_row.get("amount", "")

                    if not date or not category or not description or not raw_amount:
                        skipped_invalid += 1
                        continue

                    amount = float(raw_amount)
                    if amount <= 0:
                        skipped_invalid += 1
                        continue

                    was_inserted = db.add_expense(
                        date, category.title(), description, amount, self.db_name
                    )
                    if was_inserted:
                        inserted += 1
                    else:
                        duplicates += 1
                except ValueError:
                    skipped_invalid += 1

        return inserted, duplicates, skipped_invalid

    def export_csv(self, path: str = "exported_expenses.csv") -> int:
        """Export all database expenses back to a CSV file (Stretch Goal)."""
        expenses = self.get_all()
        with open(path, mode="w", encoding="utf-8", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["id", "date", "category", "description", "amount"])
            for exp in expenses:
                writer.writerow(
                    [exp.id, exp.date, exp.category, exp.description, f"{exp.amount:.2f}"]
                )
        return len(expenses)