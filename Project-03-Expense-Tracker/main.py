"""CSV-backed personal expense tracker."""
import csv
from datetime import date
from pathlib import Path

CSV_FILE = Path(__file__).with_name("expenses.csv")
FIELDS = ["date", "category", "description", "amount"]

def load_expenses():
    if not CSV_FILE.exists(): return []
    with CSV_FILE.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def add_expense():
    day = input(f"Date [default {date.today().isoformat()}]: ").strip() or date.today().isoformat()
    try:
        date.fromisoformat(day)
        amount = float(input("Amount: "))
        if amount <= 0: raise ValueError
    except ValueError:
        print("Enter a valid ISO date (YYYY-MM-DD) and positive amount."); return
    category = input("Category: ").strip() or "Other"
    description = input("Description: ").strip()
    new_file = not CSV_FILE.exists()
    with CSV_FILE.open("a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        if new_file: writer.writeheader()
        writer.writerow({"date": day, "category": category, "description": description, "amount": f"{amount:.2f}"})
    print("Expense saved.")

def show_expenses():
    rows = load_expenses()
    if not rows: print("No expenses recorded yet."); return
    print("\nDate         Category        Amount      Description")
    for row in rows:
        print(f"{row['date']:<12} {row['category']:<15} {float(row['amount']):>9.2f}  {row['description']}")
    print(f"\nTotal: {sum(float(r['amount']) for r in rows):.2f}")

def category_summary():
    totals = {}
    for row in load_expenses():
        totals[row["category"]] = totals.get(row["category"], 0) + float(row["amount"])
    if not totals: print("No expenses recorded yet."); return
    print("\nSpending by category:")
    for category, amount in sorted(totals.items()):
        print(f"{category}: {amount:.2f}")

def main():
    while True:
        print("\n=== Personal Expense Tracker ===")
        print("1. Add expense  2. View expenses  3. Category summary  0. Exit")
        choice = input("Select: ").strip()
        if choice == "1": add_expense()
        elif choice == "2": show_expenses()
        elif choice == "3": category_summary()
        elif choice == "0": break
        else: print("Invalid choice.")
if __name__ == "__main__":
    main()
