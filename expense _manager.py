import json
FILE_NAME = 'expenses.json'
def load_expenses():
    try:
        with open(FILE_NAME, 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return []
def save_expenses(expenses):
    with open(FILE_NAME, 'w') as file:
        json.dump(expenses, file, indent=4)
def view_expenses():
    expenses = load_expenses()

    if not expenses:
        print("No expenses found.")
        return

    for i, exp in enumerate(expenses, start=1):
        print(f"{i}. ₹{exp['amount']} | {exp['category']} | {exp['note']}")
def show_total():
    expenses = load_expenses()
    total = sum(exp["amount"] for exp in expenses)

    print(f"💰 Total Spending: ₹{total}") 