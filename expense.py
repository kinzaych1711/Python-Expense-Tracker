
def add_expense(expenses, description, category, amount):
    """
    Add a new expense to the expense list.

    Args:
        expenses (list): Existing expense records.
        description (str): Expense description.
        category (str): Expense category.
        amount (float): Expense amount.

    Returns:
        bool: True if added successfully, otherwise False.
    """
    if not description.strip():
        return False

    if not category.strip():
        return False

    if amount < 0:
     return False

    expense = {
        "description": description.strip(),
        "category": category.strip(),
        "amount": amount
    }

    expenses.append(expense)
    return True


def list_expenses(expenses):
    """
    Return all expense records.

    Args:
        expenses (list): Existing expense records.

    Returns:
        list: List of expense dictionaries.
    """
    return expenses.copy()
