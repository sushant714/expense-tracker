# Expense Tracker

A command-line Expense Tracker written in Python, organized into classes and modules. It loads and cleans data from a CSV file, lets you add and search expenses, calculates category totals, and exports a JSON report.

## Features

- **Object-Oriented Design:** Uses `Expense` and `ExpenseTracker` classes to manage records.
- **Data Cleaning & Validation:** Automatically skips blank rows, missing fields, and invalid amounts while normalizing category names (e.g., `  food  ` → `Food`).
- **Add Expenses:** Validates user input and appends new expenses directly to `expenses.csv` so they persist across restarts.
- **Case-Insensitive Search:** Finds expenses whose descriptions contain a given keyword.
- **Category Totals & Export:** Displays totals by category and exports them to `report.json`.

## Project Structure

```text
expense_tracker/
├── expenses.csv   # Stores expense records (includes sample messy rows for testing)
├── tracker.py     # Expense and ExpenseTracker classes
├── storage.py     # CSV loading/saving and JSON report export
├── main.py        # Interactive CLI menu
└── report.json    # Generated after running "Export report"
