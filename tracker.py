# Expense-Tracker Installment 6
# Author: Shan Ezekiel R. Dawal
# A personal expense tracker organized into functions


def print_banner():
    """Print the startup banner."""
    print("=" * 40)
    print("\t\tEXPENSE TRACKER")
    print("\tKnow where your money goes.")
    print("=" * 40)
    print()


def print_menu():
    """Print the main menu options."""
    print("MAIN MENU")
    print("\t[1] Add an expense")
    print("\t[2] View all expenses")
    print("\t[3] Show total spent")
    print("\t[4] Exit\n")


def print_footer(name):
    """Print the goodbye message and closing footer."""
    print(f"Goodbye, {name}!")
    print("-" * 40)
    print("Made by: Shan Ezekiel R. Dawal  |  Installment 6")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Calculate and return the tax amount."""
    return subtotal * (tax_percent / 100)


def size_message(amount):
    """Return a size description message for an expense amount."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def add_expense(expenses):
    """Prompt for expense details, append a record to expenses, and print its size message."""
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")
    expenses.append({"item": item, "amount": amount, "category": category})
    print(f"  {size_message(amount)}")


def show_expenses(expenses):
    """Print all recorded expenses numbered, or a notice if empty."""
    if len(expenses) == 0:
        print("No expenses yet.")
    else:
        for i, exp in enumerate(expenses, start=1):
            print(f"{i}. {exp['item']} ({exp['category']}):\t${exp['amount']}")


def show_total(expenses, tax_percent, budget):
    """Calculate and print expense count, totals, and budget verdict."""
    count = len(expenses)
    subtotal = 0.0
    for exp in expenses:
        subtotal += exp["amount"]

    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    over_budget = bool(total > budget)

    print("-" * 40)
    print("SUMMARY")
    print(f"Expenses:\t{count}")
    print(f"Subtotal:\t${subtotal}")
    print(f"Tax ({tax_percent}%):\t${tax}")
    print(f"Grand total:\t${total}")

    if over_budget:
        print(f"Over budget by ${total - budget}!")
    elif total > budget * 0.9:
        print(f"Careful: only ${budget - total} left.")
    else:
        print(f"Within budget. ${budget - total} left.")
    print("-" * 40)


def main():
    """Run the expense tracker main program loop."""
    print_banner()

    name = input("What's your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))
    print(f"Welcome, {name}!")

    expenses = []
    running = True

    while running:
        print_menu()
        choice = input("Choose 1-4: ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            running = False
        else:
            print("Please choose 1, 2, 3 or 4.")

    print_footer(name)


main()