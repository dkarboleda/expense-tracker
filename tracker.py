# Project: Expense Tracker - Installment 7
# Author: David Kristian M. Arboleda
# Description: Remembers expenses in expenses.csv, cleans input, and never crashes.

EXPENSES_FILE = "expenses.csv"


def print_banner():
    """Print the program banner."""
    print("-" * 40)
    print("\t\tEXPENSE TRACKER")
    print("\tKnow where your money goes.")
    print("-" * 40)


def print_menu():
    """Print the main menu options."""
    print("\nMAIN MENU")
    print("\t[1] Add an expense")
    print("\t[2] View all expenses")
    print("\t[3] Show total spent")
    print("\t[4] Exit\n")


def print_footer(name):
    """Print the closing footer with author and installment."""
    print("-" * 40)
    print(f"Goodbye, {name}!")
    print("Made by: ARBOLEDA, DAVID KRISTIAN M. | Installment 7")
    print("-" * 40)


def calculate_tax(subtotal, tax_percent):
    """Return tax amount from subtotal and tax rate."""
    return subtotal * (tax_percent / 100)


def size_message(amount):
    """Return the expense size message."""
    if amount > 200:
        return "Huge expense—are you sure?"
    if amount > 100:
        return "Big expense."
    if amount > 50:
        return "Moderate expense."
    return "Small expense."


def ask_number(prompt):
    """Ask until the user enters a valid number, then return it as a float."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a number, e.g. 4.50")


def load_expenses():
    """Load saved expenses from expenses.csv if it exists."""
    expenses = []
    try:
        with open(EXPENSES_FILE, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                parts = line.split(",")
                if len(parts) != 3:
                    continue
                item, amount, category = parts
                expenses.append({
                    "item": item.strip(),
                    "amount": float(amount.strip()),
                    "category": category.strip().lower(),
                })
        print(f"Loaded {len(expenses)} saved expenses.")
    except FileNotFoundError:
        print("No saved expenses yet.")
    return expenses


def save_expenses(expenses):
    """Save all expenses to expenses.csv."""
    with open(EXPENSES_FILE, "w", encoding="utf-8") as f:
        for expense in expenses:
            f.write(f"{expense['item']},{expense['amount']},{expense['category']}\n")


def add_expense(expenses):
    """Prompt for an expense record, clean it, append it, and save."""
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower()
    expenses.append({"item": item, "amount": amount, "category": category})
    print(size_message(amount))
    save_expenses(expenses)


def show_expenses(expenses):
    """Print all stored expenses numbered or an empty message."""
    if not expenses:
        print("No expenses yet.")
        return
    for index, expense in enumerate(expenses, start=1):
        print(f"{index}. {expense['item']} ({expense['category']}):\t${expense['amount']:.2f}")


def show_total(expenses, tax_percent, budget):
    """Print count, subtotal, tax, grand total, and budget verdict."""
    count = len(expenses)
    subtotal = 0.0
    for expense in expenses:
        subtotal += expense["amount"]
    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    left = budget - total

    print("-" * 40)
    print("SUMMARY")
    print(f"Expenses:\t{count}")
    print(f"Subtotal:\t${subtotal:.2f}")
    print(f"Tax ({tax_percent}%):\t${tax:.2f}")
    print(f"Grand total:\t${total:.2f}")

    if total > budget:
        print(f"Over budget by ${-left:.2f}!")
    elif total >= 0.9 * budget:
        print(f"Careful: only ${left:.2f} left.")
    else:
        print(f"Within budget. ${left:.2f} left.")
    print("-" * 40)


def main():
    """Run the Expense Tracker Installment 7 program."""
    print_banner()
    expenses = load_expenses()
    name = input("What's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")
    print(f"Welcome, {name}!")

    while True:
        print_menu()
        choice = input("Choose 1-4: ").strip()
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print_footer(name)
            break
        else:
            print("Please choose 1, 2, 3 or 4.")


if __name__ == "__main__":
    main()