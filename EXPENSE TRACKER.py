
import csv
from datetime import datetime
from pathlib import Path

FILE_NAME = Path(__file__).with_name("expenses.csv")

# Store expenses as dictionaries
expenses = []


# Load existing expenses from CSV
def load_expenses():
    if FILE_NAME.exists():
        with open(FILE_NAME, "r", newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                row["amount"] = float(row["amount"])
                expenses.append(row)


# Save expenses into CSV file
def save_expenses():
    with open(FILE_NAME, "w", newline="") as file:
        fieldnames = ["date", "category", "amount"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(expenses)


# Add a new expense
def add_expense():
    expense_date = input("Enter date (YYYY-MM-DD): ")

    try:
        datetime.strptime(expense_date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date! Use YYYY-MM-DD.")
        return

    category = input("Enter category: ").strip()

    if not category:
        print("Category cannot be empty!")
        return

    try:
        amount = float(input("Enter amount: "))
        if amount <= 0:
            print("Amount must be greater than zero!")
            return
    except ValueError:
        print("Please enter a valid amount!")
        return

    expense = {
        "date": expense_date,
        "category": category,
        "amount": amount
    }

    expenses.append(expense)
    save_expenses()

    print("Expense added successfully!")


# Display all expenses
def view_expenses():
    if not expenses:
        print("No expenses found.")
        return

    print("\nDate          Category       Amount")
    print("-----------------------------------")

    for expense in expenses:
        print(
            expense["date"],
            expense["category"],
            expense["amount"]
        )


# Calculate total spending by category
def category_totals():
    totals = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        if category in totals:
            totals[category] += amount
        else:
            totals[category] = amount

    print("\nTotal Spending by Category")

    for category, total in totals.items():
        print(category, ":", round(total, 2))


# Main program
load_expenses()

while True:
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Category-wise Total")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        category_totals()

    elif choice == "4":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice! Please try again.")
