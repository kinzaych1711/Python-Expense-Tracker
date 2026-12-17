
def calculate_total(expenses):
    """
    Calculate the total amount of all expenses.

    Args:
        expenses (list): List of expense dictionaries.

    Returns:
        float: Overall expense total.
    """
    total = sum(expense["amount"] for expense in expenses)
    return total


def calculate_category_totals(expenses):
    """
    Calculate total expenses for each category.

    Args:
        expenses (list): List of expense dictionaries.

    Returns:
        dict: Category-wise expense totals.
    """
    category_totals = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        category_totals[category] = (
            category_totals.get(category, 0) + amount
        )

    return category_totals


def get_unique_categories(expenses):
    """
    Get all unique expense categories.

    Args:
        expenses (list): List of expense dictionaries.

    Returns:
        set: Unique expense categories.
    """
    return {expense["category"] for expense in expenses}
