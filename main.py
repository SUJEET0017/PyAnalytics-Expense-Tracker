
from tracker import Expense, ExpenseTracker
from storage import load_expenses, append_expense, export_report

CSV_FILE = "data/expenses.csv"
REPORT_FILE = "report.json"


def main():
    expenses, skipped = load_expenses(CSV_FILE)
    tracker = ExpenseTracker(expenses)

    print(f"\nLoaded {len(expenses)} valid expenses. Skipped {skipped} invalid/blank rows.")

    while True:
        print("\n=== PyAnalytics Expense Tracker (Week 2) ===")
        print("1. Show all expenses")
        print("2. Totals by category")
        print("3. Biggest expense")
        print("4. Totals by month")
        print("5. Add expense")
        print("6. Search expenses")
        print("7. Export report (report.json)")
        print("8. Quit")

        choice = input("\nChoose an option (1-8): ").strip()

        if choice == "1":
            tracker.show_all()

        elif choice == "2":
            totals = tracker.totals_by_category()
            print("\n--- Totals by Category ---")
            for cat, total in totals.items():
                print(f"{cat}: ₹{total:.2f}")

        elif choice == "3":
            biggest = tracker.biggest_expense()
            if biggest:
                print(f"\nBiggest Expense:\n{biggest}")
            else:
                print("No expenses available.")

        elif choice == "4":
            totals = tracker.totals_by_month()
            print("\n--- Totals by Month ---")
            for month, total in totals.items():
                print(f"{month}: ₹{total:.2f}")

        elif choice == "5":
            date = input("Date (YYYY-MM-DD): ").strip()
            category = input("Category: ").strip().title()
            description = input("Description: ").strip()
            amount_str = input("Amount: ").strip()

            try:
                amount = float(amount_str)
                new_exp = Expense(date, category, description, amount)
                tracker.add_expense(new_exp)
                append_expense(CSV_FILE, new_exp)
                print("Expense added and saved to CSV!")
            except ValueError:
                print("Invalid amount! Please enter a valid number.")

        elif choice == "6":
            keyword = input("Enter keyword to search description: ")
            matches = tracker.search(keyword)
            if matches:
                print(f"\nFound {len(matches)} match(es):")
                for exp in matches:
                    print(exp)
            else:
                print("No matching expenses found.")

        elif choice == "7":
            totals = tracker.totals_by_category()
            export_report(REPORT_FILE, totals)
            print(f"Report exported successfully to {REPORT_FILE}!")

        elif choice == "8":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 8.")


if __name__ == "__main__":
    main()