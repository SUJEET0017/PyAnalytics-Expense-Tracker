
# PyAnalytics: Expense Tracker CLI (Week 1)

A menu-driven Python command-line application built as part of my Week 1 Python Internship project. It reads expense records from a CSV file and prints neat, aligned financial summaries in the terminal.

## Features
- Safely reads expense records using `with open(...)` and `csv.DictReader`
- **Show all expenses:** Displays all transactions in aligned columns with the overall total
- **Totals by category:** Groups expenses by category and verifies the grand total
- **Biggest expense:** Finds and highlights the single highest transaction
- **Totals by month (Stretch Goal):** Summarizes spending by `YYYY-MM`
- Clean menu loop with input validation and graceful exit

## Project Structure
```text
pyAnalytics/
├── data/
│   └── expenses.csv
├── main.py
└── README.md