
# Python Expense Tracker

# List to store all expense records
expenses = []

# Tuple to store fixed menu choices
menu_choices = (1, 2, 3, 4)


def add_expense():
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

        if amount < 0:
            print("Error: Negative amounts are not allowed!")
            return

    except ValueError:
        print("Error: Please enter a valid numeric amount!")
        return

    # Store expense as a dictionary
    expense = {
        "description": description,
        "category": category,
        "amount": amount
    }

    # Add dictionary to expenses list
    expenses.append(expense)

    print("Expense added successfully!")


def list_expenses():
    print("\n========== ALL EXPENSES ==========")

    if not expenses:
        print("No expenses found. Please add an expense first.")
        return

    for index, expense in enumerate(expenses, start=1):
        print(
            f"{index}. {expense['description']} | "
            f"{expense['category']} | "
            f"Rs. {expense['amount']:.2f}"
        )


def show_summary():
    print("\n========== EXPENSE SUMMARY ==========")

    if not expenses:
        print("No expenses found. Please add an expense first.")
        return

    total = 0
    category_totals = {}

    # Calculate overall and category-wise totals
    for expense in expenses:
        total += expense["amount"]

        category = expense["category"]

        if category in category_totals:
            category_totals[category] += expense["amount"]
        else:
            category_totals[category] = expense["amount"]

    print(f"\nOverall Total: Rs. {total:.2f}")

    print("\nCategory-wise Totals:")

    for category, amount in category_totals.items():
        print(f"{category}: Rs. {amount:.2f}")

    # Set stores unique categories
    unique_categories = set()

    for expense in expenses:
        unique_categories.add(expense["category"])

    print("\nUnique Categories:")

    for category in unique_categories:
        print(category)


# Main program using while loop
while True:

    print("\n========== EXPENSE TRACKER ==========")
    print("1. Add Expense")
    print("2. List Expenses")
    print("3. Show Summary")
    print("4. Exit")

    try:
        choice = int(input("\nEnter your choice: "))

    except ValueError:
        print("Invalid input! Please enter a number.")
        continue

    if choice not in menu_choices:
        print("Invalid choice! Please select 1, 2, 3, or 4.")
        continue

    if choice == 1:
        add_expense()

    elif choice == 2:
        list_expenses()

    elif choice == 3:
        show_summary()

    elif choice == 4:
        print("\nThank you for using Expense Tracker!")
        print("Goodbye!")
        break
