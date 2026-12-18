# Project: Expense Tracker - Installment 6
# Author: David Kristian M. Arboleda
# Description: Modular menu-driven expense tracker with record list and functions.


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
    print(f"Made by: {name} | Installment 6")


def calculate_tax(subtotal, tax_percent):
    """Return tax amount from subtotal and tax rate."""
    return subtotal * (tax_percent / 100)


def size_message(amount):
    """Return the expense size message."""
    if amount > 200:
        return "Huge expense are you sure?"
    if amount > 100:
        return "Big expense."
    if amount > 50:
        return "Moderate expense."
    return "Small expense."


def add_expense(expenses):
    """Prompt for an expense record and append it to expenses."""
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")
    expenses.append({"item": item, "amount": amount, "category": category})
    print(size_message(amount))


def show_expenses(expenses):
    """Print all stored expenses numbered or an empty message."""
    if not expenses:
        print("No expenses yet.")
        return
    for index, expense in enumerate(expenses, start=1):
        print(f"{index}. {expense['item']} ({expense['category']}):\t${expense['amount']}")


def show_total(expenses, tax_percent, budget):
    """Print count, subtotal, tax, grand total, and budget verdict."""
    count = len(expenses)
    subtotal = 0.0
    for expense in expenses:
        subtotal += expense["amount"]
    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax

    print("-" * 40)
    print("SUMMARY")
    print(f"Expenses:\t{count}")
    print(f"Subtotal:\t${subtotal}")
    print(f"Tax ({tax_percent}%):\t${tax}")
    print(f"Grand total:\t${total}")

    if total > budget:
        print(f"Over budget by ${total - budget}!")
    elif total > 0.9 * budget:
        print(f"Careful: only ${budget - total} left.")
    else:
        print(f"Within budget. ${budget - total} left.")
    print("-" * 40)


def main():
    """Run the Expense Tracker Installment 6 program."""
    expenses = []
    print_banner()
    name = input("What's your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))
    print(f"Welcome, {name}!")

    while True:
        print_menu()
        choice = input("Choose 1-4: ")
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print(f"Goodbye, {name}!")
            print_footer("David Kristian M. Arboleda")
            break
        else:
            print("Please choose 1, 2, 3 or 4.")


main()