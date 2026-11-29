import csv
import os
from datetime import datetime

FILE_NAME = "expenses.csv"


def save_expense(date, category, description, amount):
    file_exists = os.path.exists(FILE_NAME)

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(["Date", "Category", "Description", "Amount"])

        writer.writerow([date, category, description, amount])


def view_expenses():
    if not os.path.exists(FILE_NAME):
        print("\nNo expenses recorded yet.")
        return

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        rows = list(reader)

    if len(rows) <= 1:
        print("\nNo expenses recorded yet.")
        return

    print("\n========== EXPENSE HISTORY ==========")

    for row in rows:
        print(" | ".join(row))


def calculate_total():
    if not os.path.exists(FILE_NAME):
        print("\nNo expenses recorded yet.")
        return

    total = 0

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            total += float(row["Amount"])

    print(f"\nTotal Expenses: Rs. {total:.2f}")


def highest_expense():
    if not os.path.exists(FILE_NAME):
        print("\nNo expenses recorded yet.")
        return

    expenses = []

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            expenses.append(row)

    if not expenses:
        print("\nNo expenses recorded yet.")
        return

    highest = max(expenses, key=lambda x: float(x["Amount"]))

    print("\n========== HIGHEST EXPENSE ==========")
    print(f"Category: {highest['Category']}")
    print(f"Description: {highest['Description']}")
    print(f"Amount: Rs. {highest['Amount']}")


def category_summary():
    if not os.path.exists(FILE_NAME):
        print("\nNo expenses recorded yet.")
        return

    summary = {}

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            category = row["Category"]
            amount = float(row["Amount"])

            summary[category] = summary.get(category, 0) + amount

    if not summary:
        print("\nNo expenses recorded yet.")
        return

    print("\n========== CATEGORY SUMMARY ==========")

    for category, amount in summary.items():
        print(f"{category}: Rs. {amount:.2f}")


def add_expense():
    print("\n========== ADD EXPENSE ==========")

    category = input("Enter category: ").strip()
    description = input("Enter description: ").strip()

    try:
        amount = float(input("Enter amount (Rs.): "))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

    except ValueError:
        print("Please enter a valid numeric amount.")
        return

    date = datetime.now().strftime("%Y-%m-%d")

    save_expense(date, category, description, amount)

    print("\nExpense saved successfully!")


def main():
    while True:
        print("\n================================")
        print("       SMART EXPENSE TRACKER")
        print("================================")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Calculate Total Expenses")
        print("4. Show Highest Expense")
        print("5. Category-wise Summary")
        print("6. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            calculate_total()

        elif choice == "4":
            highest_expense()

        elif choice == "5":
            category_summary()

        elif choice == "6":
            print("\nThank you for using Smart Expense Tracker!")
            break

        else:
            print("\nInvalid choice! Please try again.")


if __name__ == "__main__":
    main()