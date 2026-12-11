# Expense-Tracker Installment 7
# Author: Shan Ezekiel R. Dawal
# A personal expense tracker with file persistence and input validation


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
    print("Made by: Shan Ezekiel R. Dawal  |  Installment 7")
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


def ask_number(prompt):
    """Ask until the user types a number and return it as a float."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a number, e.g. 4.50")


def load_expenses():
    """Load saved expenses from expenses.csv and return the list."""
    expenses = []
    try:
        with open("expenses.csv", "r") as file:
            for line in file:
                cleaned = line.strip()
                if not cleaned:
                    continue
                parts = cleaned.split(",")
                if len(parts) < 3:
                    continue
                item = parts[0].strip()
                amount = float(parts[1].strip())
                category = parts[2].strip()
                expenses.append({"item": item, "amount": amount, "category": category})
        print(f"Loaded {len(expenses)} saved expenses.")
    except FileNotFoundError:
        print("No saved expenses yet.")
    return expenses


def save_expenses(expenses):
    """Save all expense records to expenses.csv."""
    with open("expenses.csv", "w") as file:
        for exp in expenses:
            file.write(f"{exp['item']},{exp['amount']},{exp['category']}\n")


def add_expense(expenses):
    """Prompt for cleaned expense details, save to list and CSV, and print size message."""
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower()
    expenses.append({"item": item, "amount": amount, "category": category})
    save_expenses(expenses)
    print(f"  {size_message(amount)}")


def show_expenses(expenses):
    """Print all recorded expenses numbered with two decimal places, or a notice if empty."""
    if len(expenses) == 0:
        print("No expenses yet.")
    else:
        for i, exp in enumerate(expenses, start=1):
            print(f"{i}. {exp['item']} ({exp['category']}):\t${exp['amount']:.2f}")


def show_total(expenses, tax_percent, budget):
    """Calculate and print expense count, formatted totals, and budget verdict."""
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
    print(f"Subtotal:\t${subtotal:.2f}")
    print(f"Tax ({tax_percent}%):\t${tax:.2f}")
    print(f"Grand total:\t${total:.2f}")

    if over_budget:
        print(f"Over budget by ${total - budget:.2f}!")
    elif total > budget * 0.9:
        print(f"Careful: only ${budget - total:.2f} left.")
    else:
        print(f"Within budget. ${budget - total:.2f} left.")
    print("-" * 40)


def main():
    """Run the expense tracker main program loop."""
    print_banner()
    expenses = load_expenses()

    name = input("What's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")
    print(f"Welcome, {name}!")

    running = True

    while running:
        print_menu()
        choice = input("Choose 1-4: ").strip()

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