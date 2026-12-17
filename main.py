
import math

from expense import add_expense, list_expenses
from calculations import (
    calculate_total,
    calculate_category_totals,
    get_unique_categories
)


def show_menu():
    """Display the main expense tracker menu."""
    print("\n========== EXPENSE TRACKER ==========")
    print("1. Add Expense")
    print("2. List Expenses")
    print("3. Show Summary")
    print("4. Exit")


def handle_add_expense(expenses):
    """
    Get expense details and add a validated expense.

    Args:
        expenses (list): Existing expense records.

    Returns:
        None
    """
    print("\n========== ADD EXPENSE ==========")

    description = input("Enter description: ").strip()

    if not description:
        print("Error: Description cannot be empty!")
        return

    category = input("Enter category: ").strip()

    if not category:
        print("Error: Category cannot be empty!")
        return

    try:
        amount = float(input("Enter amount: "))

        if not math.isfinite(amount):
            print("Error: Please enter a finite numeric amount!")
            return

        if amount < 0:
            print("Error: Negative amounts are not allowed!")
            return

    except ValueError:
        print("Error: Please enter a valid numeric amount!")
        return

    if add_expense(expenses, description, category, amount):
        print("Expense added successfully!")
    else:
        print("Error: Unable to add expense!")


def handle_list_expenses(expenses):
    """
    Display all stored expenses.

    Args:
        expenses (list): Existing expense records.

    Returns:
        None
    """
    print("\n========== ALL EXPENSES ==========")

    records = list_expenses(expenses)

    if not records:
        print("No expenses found. Please add an expense first.")
        return

    for index, expense in enumerate(records, start=1):
        print(
            f"{index}. {expense['description']} | "
            f"{expense['category']} | "
            f"Rs. {expense['amount']:.2f}"
        )


def handle_summary(expenses):
    """
    Display overall and category-wise expense totals.

    Args:
        expenses (list): Existing expense records.

    Returns:
        None
    """
    print("\n========== EXPENSE SUMMARY ==========")

    if not expenses:
        print("No expenses found. Please add an expense first.")
        return

    total = calculate_total(expenses)
    category_totals = calculate_category_totals(expenses)
    unique_categories = get_unique_categories(expenses)

    print(f"\nOverall Total: Rs. {total:.2f}")

    print("\nCategory-wise Totals:")

    for category, amount in category_totals.items():
        print(f"{category}: Rs. {amount:.2f}")

    print("\nUnique Categories:")

    for category in sorted(unique_categories):
        print(category)


def main():
    """Run the expense tracker application."""
    expenses = []

    while True:
        show_menu()

        try:
            choice = int(input("\nEnter your choice: "))

        except ValueError:
            print("Invalid input! Please enter a number.")
            continue

        if choice == 1:
            handle_add_expense(expenses)

        elif choice == 2:
            handle_list_expenses(expenses)

        elif choice == 3:
            handle_summary(expenses)

        elif choice == 4:
            print("\nThank you for using Expense Tracker!")
            print("Goodbye!")
            break

        else:
            print("Invalid choice! Please select 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
