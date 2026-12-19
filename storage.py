import csv
import json
import os
from tracker import Expense

CSV_FILE = "expenses.csv"
REPORT_FILE = "report.json"
FIELDNAMES = ["date", "category", "description", "amount"]


def load_expenses(filepath=CSV_FILE):
    expenses = []
    skipped = 0

    if not os.path.exists(filepath):
        return expenses, skipped

    with open(filepath, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            # Skip completely blank rows
            if not row or all(not (val or "").strip() for val in row.values()):
                skipped += 1
                continue

            date = (row.get("date") or "").strip()
            category = (row.get("category") or "").strip().title()
            description = (row.get("description") or "").strip()
            raw_amount = (row.get("amount") or "").strip()

            # Skip rows with missing required fields or invalid amounts
            if not date or not category or not description or not raw_amount:
                skipped += 1
                continue

            try:
                amount = float(raw_amount)
            except ValueError:
                skipped += 1
                continue

            expenses.append(Expense(date, category, description, amount))

    return expenses, skipped


def save_expense(expense, filepath=CSV_FILE):
    file_exists = os.path.exists(filepath) and os.path.getsize(filepath) > 0

    with open(filepath, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        if not file_exists:
            writer.writeheader()
        writer.writerow({
            "date": expense.date,
            "category": expense.category,
            "description": expense.description,
            "amount": f"{expense.amount:.2f}",
        })


def export_report(totals, filepath=REPORT_FILE):
    with open(filepath, mode="w", encoding="utf-8") as file:
        json.dump(totals, file, indent=4)
