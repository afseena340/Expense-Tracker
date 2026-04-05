import tkinter as tk
from tkinter import messagebox
import json

FILE_NAME = "expenses.json"

def load_expenses():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except:
        return []

def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)
root = tk.Tk()
root.title("Expense Tracker")
root.geometry("400x400")

# Labels and Entries
tk.Label(root, text="Amount").pack()
amount_entry = tk.Entry(root)
amount_entry.pack()

tk.Label(root, text="Category").pack()
category_entry = tk.Entry(root)
category_entry.pack()

tk.Label(root, text="Note").pack()
note_entry = tk.Entry(root)
note_entry.pack()

# Add Expense Function (GUI version)
def add_expense_gui():
    try:
        amount = float(amount_entry.get())
        category = category_entry.get()
        note = note_entry.get()

        expense = {
            "amount": amount,
            "category": category,
            "note": note
        }

        expenses = load_expenses()
        expenses.append(expense)
        save_expenses(expenses)

        messagebox.showinfo("Success", "Expense Added!")

        amount_entry.delete(0, tk.END)
        category_entry.delete(0, tk.END)
        note_entry.delete(0, tk.END)

    except ValueError:
        messagebox.showerror("Error", "Enter valid amount!")

# View Expenses
def view_expenses_gui():
    expenses = load_expenses()
    result = ""

    for exp in expenses:
        result += f"₹{exp['amount']} | {exp['category']} | {exp['note']}\n"

    messagebox.showinfo("Expenses", result if result else "No expenses found")

# Show Total
def show_total_gui():
    expenses = load_expenses()
    total = sum(exp["amount"] for exp in expenses)
    messagebox.showinfo("Total", f"Total: ₹{total}")

# Buttons
tk.Button(root, text="Add Expense", command=add_expense_gui).pack(pady=5)
tk.Button(root, text="View Expenses", command=view_expenses_gui).pack(pady=5)
tk.Button(root, text="Show Total", command=show_total_gui).pack(pady=5)

# Run app
root.mainloop()