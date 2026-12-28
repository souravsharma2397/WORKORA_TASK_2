
import csv
import os
from datetime import datetime, date

FILE_NAME = "expenses.csv"


# ---------- AESTHETIC HEADER ----------
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def heading():
    print("=" * 50)
    print("          💰 SMART EXPENSE TRACKER")
    print("=" * 50)
    print("        Track Smart | Spend Wise ✨")
    print("-" * 50)


# ---------- CSV FILE SETUP ----------
def initialize_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Amount", "Description"])


# ---------- LOAD EXPENSES ----------
def load_expenses():
    initialize_file()

    with open(FILE_NAME, "r", newline="") as file:
        return list(csv.DictReader(file))


# ---------- ADD EXPENSE ----------
def add_expense():
    print("\n💸 ADD NEW EXPENSE")
    print("-" * 35)

    try:
        amount = float(input("Enter amount (₹): "))

        if amount <= 0:
            print("❌ Amount must be greater than zero!")
            return

        category = input("Enter category: ").strip()

        if not category:
            print("❌ Category cannot be empty!")
            return

        expense_date = input(
            "Enter date (YYYY-MM-DD) or press Enter for today: "
        ).strip()

        if expense_date == "":
            expense_date = date.today().isoformat()

        # Validate date
        datetime.strptime(expense_date, "%Y-%m-%d")

        description = input("Enter description: ").strip()

        with open(FILE_NAME, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([
                expense_date,
                category.title(),
                amount,
                description
            ])

        print("\n✅ Expense added successfully!")

    except ValueError:
        print("\n❌ Invalid amount or date format!")


# ---------- VIEW ALL EXPENSES ----------
def view_expenses():
    expenses = load_expenses()

    print("\n📋 ALL EXPENSES")
    print("-" * 65)

    if not expenses:
        print("No expenses recorded yet.")
        return

    print(f"{'Date':<13} {'Category':<15} {'Amount':>12}  Description")
    print("-" * 65)

    for expense in expenses:
        print(
            f"{expense['Date']:<13} "
            f"{expense['Category']:<15} "
            f"₹{float(expense['Amount']):>10.2f}  "
            f"{expense['Description']}"
        )

    print("-" * 65)


# ---------- CATEGORY TOTAL ----------
def category_summary():
    expenses = load_expenses()

    print("\n🗂️ EXPENSES BY CATEGORY")
    print("-" * 40)

    if not expenses:
        print("No expenses available.")
        return

    totals = {}

    for expense in expenses:
        category = expense["Category"]
        amount = float(expense["Amount"])

        totals[category] = totals.get(category, 0) + amount

    for category, total in sorted(totals.items()):
        print(f"📌 {category:<20} ₹{total:.2f}")

    print("-" * 40)
    print(f"💰 TOTAL: ₹{sum(totals.values()):.2f}")


# ---------- MONTHLY SUMMARY ----------
def monthly_summary():
    expenses = load_expenses()

    print("\n📅 MONTHLY EXPENSE SUMMARY")
    print("-" * 40)

    if not expenses:
        print("No expenses available.")
        return

    totals = {}

    for expense in expenses:
        month = expense["Date"][:7]
        amount = float(expense["Amount"])

        totals[month] = totals.get(month, 0) + amount

    for month, total in sorted(totals.items()):
        print(f"📆 {month:<15} ₹{total:.2f}")

    print("-" * 40)
    print(f"💰 TOTAL: ₹{sum(totals.values()):.2f}")


# ---------- OVERALL SUMMARY ----------
def overall_summary():
    expenses = load_expenses()

    total = sum(float(e["Amount"]) for e in expenses)

    print("\n💰 OVERALL EXPENSE SUMMARY")
    print("-" * 40)
    print(f"Total Entries : {len(expenses)}")
    print(f"Total Spending: ₹{total:.2f}")
    print("-" * 40)


# ---------- MAIN MENU ----------
def main():
    initialize_file()

    while True:
        clear_screen()
        heading()

        print("\n              MAIN MENU")
        print("\n  1. 💸 Add New Expense")
        print("  2. 📋 View All Expenses")
        print("  3. 🗂️ Category-wise Summary")
        print("  4. 📅 Monthly Summary")
        print("  5. 💰 Overall Summary")
        print("  6. 🚪 Exit")

        print("\n" + "-" * 50)

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            category_summary()

        elif choice == "4":
            monthly_summary()

        elif choice == "5":
            overall_summary()

        elif choice == "6":
            print("\n✨ Thank you for using Smart Expense Tracker!")
            print("       Track Smart | Save More 💚")
            break

        else:
            print("\n❌ Invalid choice! Please select 1-6.")

        input("\nPress Enter to return to Main Menu...")


# ---------- START PROGRAM ----------
if __name__ == "__main__":
    main()
