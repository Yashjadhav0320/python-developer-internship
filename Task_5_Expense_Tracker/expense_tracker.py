
import csv
import os
from datetime import datetime
from collections import defaultdict

FILE_NAME = "expenses.csv"

FIELDS = ["date", "description", "category", "amount"]


def initialize_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()


def add_expense():
    print("\n========== ADD EXPENSE ==========")

    description = input("Enter description: ").strip()
    category = input("Enter category: ").strip()

    if not description or not category:
        print("Description and category are required.")
        return

    try:
        amount = float(input("Enter amount (INR): "))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

        date_input = input(
            "Enter date (YYYY-MM-DD) or press Enter for today: "
        ).strip()

        if date_input:
            expense_date = datetime.strptime(
                date_input, "%Y-%m-%d"
            ).date()
        else:
            expense_date = datetime.today().date()

        with open(FILE_NAME, "a", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)

            writer.writerow({
                "date": expense_date.isoformat(),
                "description": description,
                "category": category,
                "amount": f"{amount:.2f}"
            })

        print("Expense added successfully!")

    except ValueError:
        print("Please enter a valid amount or date.")


def read_expenses():
    with open(FILE_NAME, "r", newline="") as file:
        return list(csv.DictReader(file))


def view_expenses():
    expenses = read_expenses()

    print("\n========== EXPENSE HISTORY ==========")

    if not expenses:
        print("No expenses recorded.")
        return

    for index, expense in enumerate(expenses, start=1):
        print(
            f"{index}. {expense['date']} | "
            f"{expense['description']} | "
            f"{expense['category']} | "
            f"Rs. {expense['amount']}"
        )


def spending_summary():
    expenses = read_expenses()

    if not expenses:
        print("No expense records found.")
        return

    total = 0
    categories = defaultdict(float)

    for expense in expenses:
        amount = float(expense["amount"])
        total += amount
        categories[expense["category"]] += amount

    print("\n========== SPENDING SUMMARY ==========")
    print(f"Total Expenses: Rs. {total:.2f}")

    print("\nCategory-wise Expenses:")

    for category, amount in sorted(categories.items()):
        print(f"{category}: Rs. {amount:.2f}")


def monthly_report():
    expenses = read_expenses()

    month = input(
        "\nEnter month (YYYY-MM): "
    ).strip()

    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Invalid month format.")
        return

    monthly_total = 0
    category_totals = defaultdict(float)

    for expense in expenses:
        if expense["date"].startswith(month):
            amount = float(expense["amount"])
            monthly_total += amount
            category_totals[expense["category"]] += amount

    print(f"\n========== REPORT FOR {month} ==========")
    print(f"Monthly Total: Rs. {monthly_total:.2f}")

    if not category_totals:
        print("No expenses found for this month.")
        return

    print("\nCategory-wise Report:")

    for category, amount in sorted(category_totals.items()):
        print(f"{category}: Rs. {amount:.2f}")


def main():
    initialize_file()

    while True:
        print("\n================================")
        print("       EXPENSE TRACKER")
        print("================================")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Spending Summary")
        print("4. Monthly Report")
        print("5. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            spending_summary()

        elif choice == "4":
            monthly_report()

        elif choice == "5":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
