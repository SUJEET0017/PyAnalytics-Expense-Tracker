
class Expense:
    def __init__(self, date, category, description, amount):
        self.date = date
        self.category = category
        self.description = description
        self.amount = amount

    def __str__(self):
        return f"{self.date} | {self.category:<12} | {self.description:<20} | ₹{self.amount:.2f}"


class ExpenseTracker:
    def __init__(self, expenses=None):
        self.expenses = expenses if expenses is not None else []

    def add_expense(self, expense):
        self.expenses.append(expense)

    def show_all(self):
        if not self.expenses:
            print("No expenses found.")
            return
        print(f"\n{'Date':<10} | {'Category':<12} | {'Description':<20} | Amount")
        print("-" * 60)
        for exp in self.expenses:
            print(exp)

    def totals_by_category(self):
        totals = {}
        for exp in self.expenses:
            totals[exp.category] = totals.get(exp.category, 0) + exp.amount
        return totals

    def biggest_expense(self):
        if not self.expenses:
            return None
        return max(self.expenses, key=lambda exp: exp.amount)

    def totals_by_month(self):
        totals = {}
        for exp in self.expenses:
            month = exp.date[:7]  # Extracts YYYY-MM
            totals[month] = totals.get(month, 0) + exp.amount
        return totals

    def search(self, keyword):
        keyword = keyword.strip().lower()
        return [exp for exp in self.expenses if keyword in exp.description.lower()]