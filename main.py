from tracker import Expense, ExpenseTracker
import storage


def prompt_amount():
    while True:
        raw = input("Amount: ").strip()
        try:
            amount = float(raw)
            if amount < 0:
                print("Amount must be a positive number.")
                continue
            return amount
        except ValueError:
            print("Invalid amount. Please enter a number (e.g., 12.50).")


def main():
    expenses, skipped = storage.load_expenses()
    tracker = ExpenseTracker(expenses)

    print(f"Loaded {len(expenses)} valid expense(s). Skipped {skipped} invalid/blank row(s).")

    while True:
        print("\n=== Expense Tracker ===")
        print("1. View all expenses")
        print("2. Add expense")
        print("3. Search expenses")
        print("4. View category totals")
        print("5. Export report (report.json)")
        print("6. Quit")

        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            all_expenses = tracker.get_all()
            if not all_expenses:
                print("No expenses recorded.")
            else:
                print()
                for exp in all_expenses:
                    print(exp)
                print("-" * 68)
                print(f"Total: ${tracker.grand_total():.2f}")

        elif choice == "2":
            date = input("Date (YYYY-MM-DD): ").strip()
            category = input("Category: ").strip()
            description = input("Description: ").strip()
            amount = prompt_amount()

            if not date or not category or not description:
                print("Date, category, and description are required.")
                continue

            new_expense = Expense(date, category, description, amount)
            tracker.add_expense(new_expense)
            storage.save_expense(new_expense)
            print(f"Added: {new_expense}")

        elif choice == "3":
            keyword = input("Enter keyword to search descriptions: ").strip()
            results = tracker.search(keyword)
            if not results:
                print("No matching expenses found.")
            else:
                print(f"\nFound {len(results)} match(es):")
                for exp in results:
                    print(exp)

        elif choice == "4":
            totals = tracker.category_totals()
            if not totals:
                print("No expenses recorded.")
            else:
                print("\nCategory Totals:")
                for category, total in totals.items():
                    print(f"  {category:<15} ${total:.2f}")
                print(f"  {'Grand Total':<15} ${tracker.grand_total():.2f}")

        elif choice == "5":
            totals = tracker.category_totals()
            storage.export_report(totals)
            print(f"Report exported to {storage.REPORT_FILE}.")

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()
