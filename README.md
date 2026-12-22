 # PyAnalytics: CLI Expense Tracker (SQLite Edition)

A modular Python CLI expense tracker built during my **SkillMe Python Engineering Internship**.  
In **Week 3**, the project was upgraded from CSV-based storage to a **SQLite database** with a full **`argparse` CLI** and graceful error handling.

## Features (Week 3)
- **SQLite Storage (`db.py`):** Stores expenses in `expenses.db` using parameterised queries (`?` placeholders) to prevent SQL injection.
- **Duplicate-Safe CSV Import:** Reuses Week 2 data-cleaning logic and skips duplicate or invalid rows without crashing.
- **CLI Subcommands (`argparse`):** Run `import`, `add`, `summary`, `list`, `delete`, and `export` directly from the terminal.
- **Monthly Filtering:** Filter category totals by month using `--month YYYY-MM` (`WHERE date LIKE ?`).
- **Graceful Error Handling:** Clean one-line error messages for missing files, invalid columns, or bad amounts—no raw Python tracebacks.

## Usage

```bash
# Show all commands
python main.py --help

# Import expenses from CSV into SQLite
python main.py import data/expenses.csv

# Add a new expense
python main.py add --date 2026-12-22 --category Food --description "Coffee" --amount 120

# View category summary (all time or filtered by month)
python main.py summary
python main.py summary --month 2025-03

# List all expenses with IDs
python main.py list

# Delete an expense by ID (Stretch Goal)
python main.py delete 1

# Export database back to CSV (Stretch Goal)
python main.py export --format csv