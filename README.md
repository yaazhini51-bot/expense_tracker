# Expense Tracker Using Python

## Project Description
The Expense Tracker is a simple Python application used to record and manage daily expenses.

It allows users to enter the date, category and amount of each expense. All expense details are stored in a CSV file.

## Features
- Add new expenses.
- Store expenses as dictionaries.
- View all recorded expenses.
- Calculate total spending by category.
- Validate expense date.
- Check that the amount is valid and greater than zero.
- Save expense details in a CSV file.

## Technologies Used
- Python
- CSV Module
- Dictionary
- Functions
- File Handling

## Files
- `expense_tracker.py` – Main Python program.
- `README.md` – Project documentation.
- `expenses.csv` – Stores expense records automatically.

## How to Run

1. Open the project folder in VS Code.
2. Open the terminal.
3. Run the following command:

```bash
python expense_tracker.py
```

4. Select an option from the menu.
5. Enter expense details.
6. View expenses and category-wise totals.

## Expected Output

```text
===== EXPENSE TRACKER =====
1. Add Expense
2. View Expenses
3. Category-wise Total
4. Exit

Enter your choice: 1

Enter date (YYYY-MM-DD): 2026-11-29
Enter category: Food
Enter amount: 250

Expense added successfully!
```

## Conclusion
This project helps users manage their daily expenses easily. It uses Python dictionaries and CSV file handling to store and organize expense information.
