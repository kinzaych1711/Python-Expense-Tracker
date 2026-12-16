# Python Expense Tracker

## Project Description

Python Expense Tracker is a simple menu-driven command-line application that allows users to record and manage their daily expenses. Users can add expenses, view all recorded expenses, and check overall and category-wise spending summaries.

The application uses Python collections, loops, and input validation to manage expense records. All data is stored in memory during program execution.

## Features

- Add new expenses with description, category, and amount.
- Display all recorded expenses.
- Calculate the overall expense total.
- Calculate category-wise expense totals.
- Display unique expense categories.
- Validate empty descriptions and categories.
- Reject invalid and negative amounts.
- Accept zero amounts.
- Handle empty expense records.
- Handle unsupported menu choices.
- Repeat the menu until the user selects Exit.

## Python Concepts Used

| Concept | Implementation |
|---|---|
| List | Stores all expense records. |
| Dictionary | Stores description, category, and amount for each expense. |
| Set | Displays unique expense categories. |
| Tuple | Stores fixed menu choices. |
| While Loop | Repeats the application menu until Exit. |
| For Loop | Displays expenses and calculates totals. |
| Functions | Organizes the application into reusable operations. |
| Exception Handling | Handles invalid numeric input using try-except. |

## Requirements

- Python 3.15.3
- Visual Studio Code or any Python-compatible editor
- Terminal or Command Prompt

## Python Version

Python 3.15.3

## Project Structure

```text
Python-Expense-Tracker/
│
├── expense_tracker.py
├── README.md
└── .gitignore
```

## Setup Instructions

1. Clone the repository:

```bash
git clone https://github.com/kinzaych1711/Python-Expense-Tracker.git
```

2. Open the project directory:

```bash
cd Python-Expense-Tracker
```

3. Verify the Python installation:

```bash
python --version
```

Expected output:

```text
Python 3.15.3
```

## How to Run

Run the application using:

```bash
python expense_tracker.py
```

On Windows, you can also use:

```bash
py expense_tracker.py
```

## Example Interaction

```text
========== EXPENSE TRACKER ==========

1. Add Expense
2. List Expenses
3. Show Summary
4. Exit

Enter your choice: 1

========== ADD EXPENSE ==========

Enter description: Lunch
Enter category: Food
Enter amount: 500

Expense added successfully!

Enter your choice: 1

Enter description: Bus Fare
Enter category: Transport
Enter amount: 100

Expense added successfully!

Enter your choice: 3

========== EXPENSE SUMMARY ==========

Overall Total: Rs. 600.00

Category-wise Totals:
Food: Rs. 500.00
Transport: Rs. 100.00

Unique Categories:
Food
Transport

Enter your choice: 4

Thank you for using Expense Tracker!
Goodbye!
```

## Input Validation

The application handles the following invalid inputs:

- Empty expense descriptions are rejected.
- Empty expense categories are rejected.
- Non-numeric amounts are rejected.
- Negative amounts are rejected.
- Zero amounts are accepted.
- Invalid menu choices display an error message.
- Empty expense lists display a helpful message.

## Data Storage

All expense records are stored in a Python list of dictionaries during program execution. The data is temporary and is not saved to a file or database. Expenses are cleared when the application terminates.

## Author

Kinza Ramzan

## Project Status

Completed – Day 3 Python Assignment.