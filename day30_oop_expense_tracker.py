
# Day 30 - OOP : Expense + ExpenseTracker (load/save/add/list)

import json
import os


class Expense:
    def __init__(self, date, category, amount, note):
        self.date = date
        self.category = category
        self.amount = amount
        self.note = note

    def __str__(self):
        return f"{self.date} | {self.category:<10} | {self.amount:>8.2f} | {self.note}"

    def to_dict(self):
        return {
            "date": self.date,
            "category": self.category,
            "amount": self.amount,
            "note": self.note,
        }

    @staticmethod
    def from_dict(data):
        return Expense(
            data.get("date", ""),
            data.get("category", ""),
            float(data.get("amount", 0.0)),
            data.get("note", ""),
        )


class ExpenseTracker:
    def __init__(self, filename="expenses.json"):
        self.filename = filename
        self.expenses = []  # list[Expense]

    def load(self):
        """Load expenses from JSON file into self.expenses as Expense objects."""
        if not os.path.exists(self.filename):
            self.expenses = []
            return

        try:
            with open(self.filename, "r", encoding="utf-8") as f:
                data = json.load(f)

            if not isinstance(data, list):
                self.expenses = []
                return

            self.expenses = [Expense.from_dict(item) for item in data]

        except json.JSONDecodeError:
            print("Chyba: JSON soubor je poškozený nebo prázdný.")
            self.expenses = []

    def save(self):
        """Save self.expenses into JSON file."""
        data = [e.to_dict() for e in self.expenses]
        with open(self.filename, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def add_expense(self):
        """Interactive input -> creates Expense -> appends -> saves."""
        print("\n--- ADD NEW EXPENSE ---")

        date = input("Enter date (YYYY-MM-DD): ").strip()
        category = input("Enter category: ").strip().lower()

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

        e = Expense(date, category, amount, note)
        self.expenses.append(e)
        self.save()
        print("Expense added and saved.")

    def list_expenses(self):
        """Print all expenses sorted by date (newest first)."""
        if not self.expenses:
            print("No expenses yet.")
            return

        sorted_list = sorted(self.expenses, key=lambda e: e.date, reverse=True)

        print("\n--- EXPENSES (newest first) ---")
        print(f"{'Date':<12} {'Category':<10} {'Amount':>10}  Note")
        print("-" * 55)

        for e in sorted_list:
            print(f"{e.date:<12} {e.category:<10} {e.amount:>10.2f}  {e.note}")


def main():
    tracker = ExpenseTracker("expenses.json")
    tracker.load()

    while True:
        print("\n=== EXPENSE TRACKER (OOP) ===")
        print("1) Add expense")
        print("2) List expenses")
        print("0) Exit")

        choice = input("Choose option: ").strip()

        if choice == "1":
            tracker.add_expense()
        elif choice == "2":
            tracker.list_expenses()
        elif choice == "0":
            print("Goodbye 👋")
            break
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()
