import argparse
import sqlite3
import sys

from tracker import ExpenseTracker


def build_parser() -> argparse.ArgumentParser:
    """Configure CLI arguments and subcommands."""
    parser = argparse.ArgumentParser(
        prog="pyAnalytics",
        description="PyAnalytics CLI Expense Tracker (SQLite Edition)",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    # 1. import command
    import_parser = subparsers.add_parser(
        "import", help="Import expenses from a CSV file into SQLite"
    )
    import_parser.add_argument("path", help="Path to the CSV file (e.g. data/expenses.csv)")

    # 2. add command
    add_parser = subparsers.add_parser("add", help="Add a single expense")
    add_parser.add_argument("--date", required=True, help="Date in YYYY-MM-DD format")
    add_parser.add_argument("--category", required=True, help="Expense category (e.g. Food)")
    add_parser.add_argument("--description", required=True, help="Short description")
    add_parser.add_argument("--amount", required=True, help="Expense amount (positive number)")

    # 3. summary command
    summary_parser = subparsers.add_parser(
        "summary", help="Show total spending by category"
    )
    summary_parser.add_argument(
        "--month",
        help="Filter summary by month in YYYY-MM format (e.g. 2025-03)",
    )

    # 4. list command (helpful to view IDs)
    subparsers.add_parser("list", help="List all saved expenses with their IDs")

    # 5. delete command (Stretch Goal)
    delete_parser = subparsers.add_parser(
        "delete", help="Delete an expense by its ID"
    )
    delete_parser.add_argument("id", type=int, help="ID of the expense to delete")

    # 6. export command (Stretch Goal)
    export_parser = subparsers.add_parser(
        "export", help="Export database expenses to a file"
    )
    export_parser.add_argument(
        "--format",
        choices=["csv"],
        default="csv",
        help="Export format (default: csv)",
    )
    export_parser.add_argument(
        "--output",
        default="exported_expenses.csv",
        help="Output file path (default: exported_expenses.csv)",
    )

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    tracker = ExpenseTracker()

    try:
        if args.command == "import":
            inserted, duplicates, skipped = tracker.import_csv(args.path)
            print(
                f"Import complete: {inserted} added, {duplicates} duplicate(s) skipped, "
                f"{skipped} invalid row(s) ignored."
            )

        elif args.command == "add":
            was_inserted = tracker.add_expense(
                args.date, args.category, args.description, args.amount
            )
            if was_inserted:
                print(
                    f"Added expense: {args.date} | {args.category.title()} | "
                    f"{args.description} | {float(args.amount):.2f}"
                )
            else:
                print("Skipped: This exact expense already exists in the database.")

        elif args.command == "summary":
            totals = tracker.totals_by_category(month=args.month)
            title = (
                f"Expense Summary ({args.month})"
                if args.month
                else "Expense Summary (All Time)"
            )
            print(f"\n{title}")
            print("-" * 40)

            if not totals:
                print("No expenses found for this period.")
            else:
                grand_total = 0.0
                for category, total in totals:
                    print(f"{category:<25} {total:>12.2f}")
                    grand_total += total
                print("-" * 40)
                print(f"{'GRAND TOTAL':<25} {grand_total:>12.2f}\n")

        elif args.command == "list":
            expenses = tracker.get_all()
            if not expenses:
                print("No expenses found in the database.")
                return
            print(f"\n{'ID':<5} {'Date':<12} {'Category':<15} {'Description':<25} {'Amount':>10}")
            print("-" * 72)
            for exp in expenses:
                print(
                    f"{exp.id:<5} {exp.date:<12} {exp.category:<15} "
                    f"{exp.description:<25} {exp.amount:>10.2f}"
                )
            print()

        elif args.command == "delete":
            if tracker.delete_expense(args.id):
                print(f"Deleted expense with ID {args.id}.")
            else:
                print(f"Error: No expense found with ID {args.id}.")

        elif args.command == "export":
            if args.format == "csv":
                count = tracker.export_csv(args.output)
                print(f"Exported {count} expense(s) to '{args.output}'.")

    except FileNotFoundError as e:
        print(f"Error: {e}")
        sys.exit(1)
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)
    except sqlite3.Error as e:
        print(f"Database error: {e}")
        sys.exit(1)
    except PermissionError:
        print("Error: Permission denied while accessing the file.")
        sys.exit(1)


if __name__ == "__main__":
    main()