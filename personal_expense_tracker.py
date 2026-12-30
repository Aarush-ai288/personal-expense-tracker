import csv
import math


FILE_NAME = "expenses.csv"


def load_expenses():
    expenses = []

    try:
        with open(FILE_NAME, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                expenses.append({
                    "name": row["name"],
                    "amount": float(row["amount"]),
                    "category": row["category"]
                })

    except FileNotFoundError:
        pass

    return expenses


def save_expenses(expenses):
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["name", "amount", "category"]
        )

        writer.writeheader()
        writer.writerows(expenses)


def add_expense(expenses):
    while True:
        name = input("Expense name: ").strip()

        if name:
            break

        print("Expense name cannot be empty.")

    while True:
        try:
            amount = float(input("Expense amount: "))

            if not math.isfinite(amount) or amount <= 0:
                raise ValueError

            break

        except ValueError:
            print("Please enter a valid positive number.")

    while True:
        category = input("Category: ").strip()

        if category:
            break

        print("Category cannot be empty.")

    expenses.append({
        "name": name,
        "amount": amount,
        "category": category
    })

    save_expenses(expenses)

    print("\nExpense added successfully!\n")


def view_expenses(expenses):
    print("\n===== ALL EXPENSES =====\n")

    if len(expenses) == 0:
        print("No expenses stored.")

    else:
        for i in range(len(expenses)):
            print(
                f"{i + 1}. {expenses[i]['name']} | "
                f"${expenses[i]['amount']:.2f} | "
                f"{expenses[i]['category']}"
            )

    print()


def calculate_total(expenses):
    print("\n===== TOTAL SPENDING =====\n")

    if len(expenses) == 0:
        print("No spending to display.")

    else:
        total = 0

        for expense in expenses:
            total += expense["amount"]

        print(f"Total spending: ${total:.2f}")

    print()


def display_by_category(expenses):
    print("\n===== SPENDING BY CATEGORY =====\n")

    if len(expenses) == 0:
        print("No spending to display.")

    else:
        categories = {}

        for expense in expenses:
            category = expense["category"]

            categories[category] = (
                categories.get(category, 0) + expense["amount"]
            )

        for category, total in categories.items():
            print(f"{category}: ${total:.2f}")

    print()


def clear_expenses(expenses):
    user = input(
        "Are you sure you want to clear all expenses? (Y/N): "
    )

    if user.strip().upper() == "Y":
        save_expenses([])
        expenses.clear()

        print("\nAll expenses deleted successfully!\n")

    else:
        print("\nDeletion cancelled.\n")


def main():
    expenses = load_expenses()

    print("===== EXPENSE TRACKER =====\n")

    while True:
        print("1. Add an expense")
        print("2. View all expenses")
        print("3. View total spending")
        print("4. View spending by category")
        print("5. Exit")
        print("6. Clear all expenses")

        try:
            num = int(input("\nYour Selection: "))

            if num < 1 or num > 6:
                raise ValueError

        except ValueError:
            print("\nPlease enter a number 1-6.\n")
            continue

        if num == 1:
            add_expense(expenses)

        elif num == 2:
            view_expenses(expenses)

        elif num == 3:
            calculate_total(expenses)

        elif num == 4:
            display_by_category(expenses)

        elif num == 5:
            print("\nGoodbye!")
            break

        elif num == 6:
            clear_expenses(expenses)


if __name__ == "__main__":
    main()