
import csv
import json
from tracker import Expense


def load_expenses(filepath):
    expenses = []
    skipped = 0

    with open(filepath, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            try:
                date = (row.get("date") or "").strip()
                category = (row.get("category") or "").strip().title()
                description = (row.get("description") or "").strip()
                amount_str = (row.get("amount") or "").strip()

                # Skip if any required field is empty
                if not date or not category or not description or not amount_str:
                    skipped += 1
                    continue

                amount = float(amount_str)
                expenses.append(Expense(date, category, description, amount))

            except ValueError:
                # Catches bad numbers like "abc"
                skipped += 1

    return expenses, skipped


def append_expense(filepath, expense):
    with open(filepath, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([expense.date, expense.category, expense.description, expense.amount])


def export_report(filepath, category_totals):
    # Round totals to 2 decimal places for a clean JSON file
    clean_totals = {cat: round(total, 2) for cat, total in category_totals.items()}
    with open(filepath, mode="w", encoding="utf-8") as file:
        json.dump(clean_totals, file, indent=4)