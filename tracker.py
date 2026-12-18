# Expense Tracker - Installment 6: Every Job a Function
# Author: Jhillian Denice A. Baniqued
# Description: The menu tracker, now with functions for each job.


def print_banner():
    """Print the welcome banner."""
    print("=" * 40)
    print("\t\tEXPENSE TRACKER")
    print("\tKnow where your money goes.")
    print("=" * 40)


def print_menu():
    """Print the main menu."""
    print()
    print("MAIN MENU")
    print("\t[1] Add an expense")
    print("\t[2] View all expenses")
    print("\t[3] Show total spent")
    print("\t[4] Exit")


def print_footer(name):
    """Say goodbye to the user and print the footer."""
    print(f"Goodbye, {name}!")
    print("-" * 40)
    print("Made by: Jhillian Denice A. Baniqued | Installment 6")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Return the tax on the subtotal."""
    return subtotal * tax_percent / 100


def size_message(amount):
    """Return a message describing how big an expense is."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def add_expense(expenses):
    """Ask for one expense and add it to the list as a record."""
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")
    expenses.append({"item": item, "amount": amount, "category": category})
    print("  " + size_message(amount))


def show_expenses(expenses):
    """Print every expense in the list, numbered."""
    if len(expenses) == 0:
        print("  No expenses yet.")
    else:
        number = 1
        for expense in expenses:
            print(f"  {number}. {expense['item']} ({expense['category']}):\t${expense['amount']}")
            number += 1


def show_total(expenses, tax_percent, budget):
    """Print the count, subtotal, tax, grand total and budget verdict."""
    count = len(expenses)
    subtotal = 0
    for expense in expenses:
        subtotal += expense["amount"]
    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    left = budget - total
    print(f"\tExpenses:\t{count}")
    print(f"\tSubtotal:\t${subtotal}")
    print(f"\tTax ({tax_percent}%):\t${tax}")
    print(f"\tGrand total:\t${total}")
    if total > budget:
        print(f"\tOver budget by ${total - budget}!")
    elif total > budget * 0.9:
        print(f"\tCareful: only ${left} left.")
    else:
        print(f"\tWithin budget. ${left} left.")


def main():
    """Run the expense tracker."""
    print_banner()
    name = input("What's your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))
    print(f"Welcome, {name}!")

    expenses = []
    choice = ""
    while choice != "4":
        print_menu()
        choice = input("Choose 1-4: ")
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print_footer(name)
        else:
            print("  Please choose 1, 2, 3 or 4.")


main()