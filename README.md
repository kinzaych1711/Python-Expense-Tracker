# Python Expense Tracker

## Project Description

Python Expense Tracker is a simple menu-driven command-line application that allows users to record and manage their daily expenses. Users can add expenses, view all recorded expenses, and check overall and category-wise spending summaries.

The application is refactored into separate Python modules. It uses reusable functions, input validation, and in-memory data storage.

## Features

- Add new expenses with description, category, and amount.
- Display all recorded expenses.
- Calculate overall expense totals.
- Calculate category-wise expense totals.
- Display unique expense categories.
- Validate empty descriptions and categories.
- Reject invalid and negative amounts.
- Accept zero amounts.
- Handle empty expense records.
- Handle invalid menu choices.
- Repeat the menu until the user selects Exit.

## Python Concepts Used

| Concept | Implementation |
|---|---|
| List | Stores expense records. |
| Dictionary | Stores details of each expense. |
| Set | Stores unique expense categories. |
| Functions | Organize reusable operations. |
| Modules | Separate expense operations, calculations, and application logic. |
| While Loop | Repeats the application menu. |
| For Loop | Displays expenses and category totals. |
| Exception Handling | Handles invalid numeric input. |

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
├── main.py
├── expense.py
├── calculations.py
├── expense_tracker.py
├── README.md
└── .gitignore
```

## Module Description

### 1. main.py
- Acts as the main entry point of the application.
- Displays the menu and handles user interaction.
- Imports functions from other modules.
- Manages the expense list during program execution.

### 2. expense.py
- Contains reusable functions for adding and listing expenses.
- Accepts expense data through function parameters.
- Returns useful results instead of handling user input.

### 3. calculations.py
- Calculates the overall expense total.
- Calculates category-wise expense totals.
- Returns unique expense categories.
- Performs calculations without interactive input.

## Setup Instructions

1. Clone the repository:

```bash
git clone https://github.com/kinzaych1711/Python-Expense-Tracker.git
```

2. Open the project directory:

```bash
cd Python-Expense-Tracker
```

3. Verify Python installation:

```bash
python --version
```

## How to Run

Run the application from the project directory:

```bash
python main.py
```

On Windows, you can also use:

```bash
py main.py
```

## Example Interaction

```text
========== EXPENSE TRACKER ==========

1. Add Expense
2. List Expenses
3. Show Summary
4. Exit

Enter your choice: 1

Enter description: Grocery
Enter category: Food
Enter amount: 1500

Expense added successfully!

Enter your choice: 1

Enter description: Bus Fare
Enter category: Transport
Enter amount: 500

Expense added successfully!

Enter your choice: 3

========== EXPENSE SUMMARY ==========

Overall Total: Rs. 2000.00

Category-wise Totals:
Food: Rs. 1500.00
Transport: Rs. 500.00

Unique Categories:
Food
Transport

Enter your choice: 4

Thank you for using Expense Tracker!
Goodbye!
```

## Input Validation

The application handles the following cases:

- Empty descriptions and categories are rejected.
- Non-numeric amounts are rejected.
- Negative amounts are rejected.
- Zero amounts are accepted.
- Invalid menu choices display an error message.
- Empty expense lists display a helpful message.

## Data Storage

All expense records are stored in a Python list of dictionaries during program execution. The expense list is initialized inside the main function and passed to other functions when required.

No persistent storage is used. Expenses are cleared when the application terminates.

## Author

Kinza Ramzan

## Project Status

Completed – Day 4 Python Assignment.