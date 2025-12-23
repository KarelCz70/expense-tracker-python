# mini_expenses_json.py
# Mini Project: Expense Tracker (JSON)
# Day 29–30 practice
# File: mini_expenses_json.py
# Data file: expenses.json

import json
import os


# -----------------------------
# LOAD & SAVE
# -----------------------------

def load_expenses():
    """
    Load expenses from expenses.json.
    If file does not exist, return empty list.
    """
    if not os.path.exists("expenses.json"):
        return []

    try:
        with open("expenses.json", "r", encoding="utf-8") as f:
            data = json.load(f)

        # Ochrana: kdyby soubor nebyl list
        if not isinstance(data, list):
            return []

        return data

    except json.JSONDecodeError:
        # Soubor existuje, ale je rozbitý JSON
        print("Chyba: expenses.json není validní JSON.")
        return []
def save_expenses(expenses):
    """
    Save expenses list into expenses.json (pretty JSON).
    """
    with open("expenses.json", "w", encoding="utf-8") as f:
        json.dump(expenses, f, ensure_ascii=False, indent=2)

   


# -----------------------------
# CORE FEATURES
# -----------------------------

def add_expense(expenses):
    """
    Add new expense:
    - date (YYYY-MM-DD)
    - category
    - amount (float)
    - note (optional)
    """
    print("\n--- ADD NEW EXPENSE ---")

    date = input("Enter date (YYYY-MM-DD): ").strip()
    category = input("Enter category (food/transport/home/fun/...): ").strip().lower()

    # amount
    while True:
        amount_text = input("Enter amount: ").strip()
        try:
            amount = float(amount_text.replace(",", "."))
            if amount <= 0:
                print("Amount must be > 0.")
                continue
            break
        except ValueError:
            print("Amount must be a number. Try again.")

    note = input("Note (optional): ").strip().replace(";", ",")

    expense = {
        "date": date,
        "category": category,
        "amount": amount,
        "note": note
    }

    expenses.append(expense)
    print("Expense added.")



def list_expenses(expenses):
    """
    Print all expenses sorted by date (newest first).
    """
    if not expenses:
        print("No expenses yet.")
        return

    # seřadíme podle date sestupně (YYYY-MM-DD jde třídit jako text)
    sorted_expenses = sorted(expenses, key=lambda e: e["date"], reverse=True)

    print("\n--- EXPENSES (newest first) ---")
    print(f"{'Date':<12} {'Category':<12} {'Amount':>10}  Note")
    print("-" * 50)

    for e in sorted_expenses:
        date = e.get("date", "")
        category = e.get("category", "")
        amount = e.get("amount", 0)
        note = e.get("note", "")

        print(f"{date:<12} {category:<12} {amount:>10.2f}  {note}")

def filter_by_category(expenses):
    """
    Ask for category and print matching expenses.
    """
    if not expenses:
        print("No expenses yet.")
        return

    category = input("Enter category to filter by: ").strip().lower()

    filtered = []

    for e in expenses:
        if e.get("category", "").lower() == category:
            filtered.append(e)

    if not filtered:
        print(f"No expenses found for category '{category}'.")
        return

    # seřadíme podle data (nejnovější nahoře)
    filtered = sorted(filtered, key=lambda e: e["date"], reverse=True)

    print(f"\n--- EXPENSES: {category.upper()} ---")
    print(f"{'Date':<12} {'Category':<12} {'Amount':>10}  Note")
    print("-" * 50)

    for e in filtered:
        print(
            f"{e['date']:<12} "
            f"{e['category']:<12} "
            f"{e['amount']:>10.2f}  "
            f"{e['note']}"
        )
  

def monthly_summary(expenses):
    """
    Ask for YYYY-MM and print:
    - count of expenses
    - total amount
    - average amount
    """
    if not expenses:
        print("No expenses yet.")
        return

    month = input("Enter month (YYYY-MM): ").strip()

    monthly = []

    for e in expenses:
        if e.get("date", "").startswith(month):
            monthly.append(e)

    if not monthly:
        print(f"No expenses found for {month}.")
        return

    total = 0.0
    for e in monthly:
        total += e.get("amount", 0)

    count = len(monthly)
    average = total / count if count > 0 else 0

    print(f"\n--- SUMMARY FOR {month} ---")
    print(f"Number of expenses: {count}")
    print(f"Total amount: {total:.2f}")
    print(f"Average per expense: {average:.2f}")



def top_expenses(expenses):
    """
    Print TOP 5 expenses by amount (highest first).
    """
    if not expenses:
        print("No expenses yet.")
        return

    # seřadíme podle amount (největší první)
    sorted_by_amount = sorted(expenses, key=lambda e: e.get("amount", 0), reverse=True)

    top_n = 5
    top_list = sorted_by_amount[:top_n]

    print(f"\n--- TOP {len(top_list)} BIGGEST EXPENSES ---")
    print(f"{'Date':<12} {'Category':<12} {'Amount':>10}  Note")
    print("-" * 50)

    for e in top_list:
        print(
            f"{e['date']:<12} "
            f"{e['category']:<12} "
            f"{e['amount']:>10.2f}  "
            f"{e['note']}"
        )



# -----------------------------
# MENU
# -----------------------------

def main():
    expenses = load_expenses()

    while True:
        print("\n=== EXPENSE TRACKER ===")
        print("1) Add expense")
        print("2) List expenses")
        print("3) Filter by category")
        print("4) Monthly summary")
        print("5) Top 5 biggest expenses")
        print("0) Exit")

        choice = input("Choose option: ").strip()

        if choice == "1":
            add_expense(expenses)
            save_expenses(expenses)

        elif choice == "2":
            list_expenses(expenses)

        elif choice == "3":
            filter_by_category(expenses)

        elif choice == "4":
            monthly_summary(expenses)

        elif choice == "5":
            top_expenses(expenses)

        elif choice == "0":
            print("Goodbye 👋")
            break

        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()
