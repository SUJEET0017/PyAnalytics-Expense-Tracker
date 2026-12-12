import csv
from pathlib import Path


def load_expenses(path):
    expenses = []
    with open(path, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            row["amount"] = float(row["amount"])
            expenses.append(row)
    return expenses


def total_spent(expenses):
    total = 0.0
    for expense in expenses:
        total += expense["amount"]
    return total


def totals_by_category(expenses):
    totals = {}
    for expense in expenses:
        cat = expense["category"]
        totals[cat] = totals.get(cat, 0.0) + expense["amount"]
    return totals


def biggest_expense(expenses):
    if not expenses:
        return None
    biggest = expenses[0]
    for expense in expenses:
        if expense["amount"] > biggest["amount"]:
            biggest = expense
    return biggest


def totals_by_month(expenses):
    monthly = {}
    for expense in expenses:
        month = expense["date"][:7]
        monthly[month] = monthly.get(month, 0.0) + expense["amount"]
    return monthly


def print_grouped_totals(title, label, totals_dict):
    print("\n" + "=" * 30)
    print(f"  {title}")
    print("=" * 30)
    print(f"{label:<15} {'Total (INR)':>14}")
    print("-" * 30)
    for key, amount in sorted(totals_dict.items()):
        print(f"{key:<15} {amount:>14.2f}")
    print("-" * 30)
    print(f"{'OVERALL TOTAL':<15} {sum(totals_dict.values()):>14.2f}")
    print("=" * 30)


def main():
    data_path = Path(__file__).parent / "data" / "expenses.csv"

    try:
        expenses = load_expenses(data_path)
    except FileNotFoundError:
        print(f"Error: File nahi mili -> {data_path}")
        return

    if not expenses:
        print("CSV file khali hai.")
        return

    while True:
        print("\n====== PyAnalytics: Expense Tracker ======")
        print("1) Show all expenses")
        print("2) Totals by category")
        print("3) Biggest expense")
        print("4) Totals by month")
        print("5) Quit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            print("\n" + "=" * 56)
            print(f"{'Date':<12} {'Category':<13} {'Description':<18} {'Amount':>10}")
            print("-" * 56)
            for e in expenses:
                print(
                    f"{e['date']:<12} {e['category']:<13} "
                    f"{e['description']:<18} {e['amount']:>10.2f}"
                )
            print("-" * 56)
            print(f"{'OVERALL TOTAL':<45} {total_spent(expenses):>10.2f}")
            print("=" * 56)

        elif choice == "2":
            cat_totals = totals_by_category(expenses)
            print_grouped_totals("TOTALS BY CATEGORY", "Category", cat_totals)

        elif choice == "3":
            top = biggest_expense(expenses)
            print("\n" + "=" * 38)
            print("  BIGGEST EXPENSE")
            print("=" * 38)
            print(f"{'Date:':<14} {top['date']}")
            print(f"{'Category:':<14} {top['category']}")
            print(f"{'Description:':<14} {top['description']}")
            print(f"{'Amount:':<14} {top['amount']:.2f}")
            print("=" * 38)

        elif choice == "4":
            month_totals = totals_by_month(expenses)
            print_grouped_totals("TOTALS BY MONTH", "Month", month_totals)

        elif choice == "5":
            print("\nGoodbye! Thanks for using PyAnalytics.")
            break

        else:
            print("\nInvalid option! Please 1 se 5 ke beech number daalo.")


if __name__ == "__main__":
    main() 