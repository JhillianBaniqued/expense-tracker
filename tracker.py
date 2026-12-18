# Expense Tracker - Installment 7: Remembers and Never Crashes
# Author: Jhillian Denice A. Baniqued
# Description: The finished tracker. 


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
    print("Made by: Jhillian Denice A. Baniqued | Installment 7")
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


def ask_number(prompt):
    """Ask until the user types a number. Return it as a float."""
    while True:
        answer = input(prompt).strip()
        try:
            return float(answer)
        except ValueError:
            print("  Please enter a number, e.g. 4.50")


def load_expenses():
    """Read expenses.csv and return the list of expense records."""
    expenses = []
    try:
        with open("expenses.csv", "r") as file:
            for line in file:
                line = line.strip()
                if line == "":
                    continue
                parts = line.split(",")
                expenses.append({"item": parts[0],
                                 "amount": float(parts[1]),
                                 "category": parts[2]})
        print(f"Loaded {len(expenses)} saved expenses.")
    except FileNotFoundError:
        print("No saved expenses yet.")
    return expenses


def save_expenses(expenses):
    """Rewrite expenses.csv with every expense in the list."""
    with open("expenses.csv", "w") as file:
        for expense in expenses:
            file.write(f"{expense['item']},{expense['amount']},{expense['category']}\n")


def add_expense(expenses):
    """Ask for one expense, add it to the list as a record, and save."""
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower()
    expenses.append({"item": item, "amount": amount, "category": category})
    print("  " + size_message(amount))
    save_expenses(expenses)


def show_expenses(expenses):
    """Print every expense in the list, numbered."""
    if len(expenses) == 0:
        print("  No expenses yet.")
    else:
        number = 1
        for expense in expenses:
            print(f"  {number}. {expense['item']} ({expense['category']}):\t${expense['amount']:.2f}")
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
    print(f"\tSubtotal:\t${subtotal:.2f}")
    print(f"\tTax ({tax_percent}%):\t${tax:.2f}")
    print(f"\tGrand total:\t${total:.2f}")
    if total > budget:
        print(f"\tOver budget by ${total - budget:.2f}!")
    elif total > budget * 0.9:
        print(f"\tCareful: only ${left:.2f} left.")
    else:
        print(f"\tWithin budget. ${left:.2f} left.")


def main():
    """Run the expense tracker."""
    print_banner()
    expenses = load_expenses()
    name = input("What's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")
    print(f"Welcome, {name}!")

    choice = ""
    while choice != "4":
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
        else:
            print("  Please choose 1, 2, 3 or 4.")

main()