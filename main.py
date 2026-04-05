import json
FILE_NAME = 'expenses.json'

def add_expense():
    raise NotImplementedError

def view_expenses():
    raise NotImplementedError

def show_total():
    raise NotImplementedError


def main():
    while True:
        print("\n--- Expense Tracker ---")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Show Total")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            show_total()
        elif choice == "4":
            print("Goodbye 👋")
            break
        else:
            print("Invalid choice")
        
if __name__ == "__main__":
    main()