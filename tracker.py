class Expense:
    def __init__(self, date, category, description, amount):
        self.date = date.strip()
        self.category = category.strip().title()
        self.description = description.strip()
        self.amount = float(amount)

    def __str__(self):
        return f"{self.date} | {self.category:<15} | {self.description:<25} | ${self.amount:.2f}"


class ExpenseTracker:
    def __init__(self, expenses=None):
        self.expenses = expenses if expenses is not None else []

    def add_expense(self, expense):
        self.expenses.append(expense)

    def get_all(self):
        return self.expenses

    def search(self, keyword):
        term = keyword.strip().lower()
        return [exp for exp in self.expenses if term in exp.description.lower()]

    def category_totals(self):
        totals = {}
        for exp in self.expenses:
            totals[exp.category] = round(totals.get(exp.category, 0.0) + exp.amount, 2)
        return totals

    def grand_total(self):
        return round(sum(exp.amount for exp in self.expenses), 2)
