

import csv
import os
from datetime import datetime

FILE_NAME = "expenses.csv"


class ExpenseTracker:

    def __init__(self):
        self.expenses = []
        self.load_expenses()

    # Load previous expenses
    def load_expenses(self):
        if os.path.exists(FILE_NAME):
            try:
                with open(FILE_NAME, "r", newline="") as file:
                    reader = csv.DictReader(file)
                    self.expenses = list(reader)
            except (OSError, csv.Error):
                print("Error found")

    # Add new expense
    def add_expense(self):
        try:
            date = input("Enter date (YYYY/MM/DD: ").strip()
            datetime.strptime(date, "%Y-%m-%d")

            category = input("Enter category:").strip()
            description = input("Enter description:").strip()

            if not category or not description:
                print("Category and description are not found")
                return

            amount = float(input("Enter amount: "))

            if amount <= 0:
                print(" This amount is not accepted")
                return

            expense = {
                "Date": date,
                "Category": category,
                "Description": description,
                "Amount": amount
            }

            self.expenses.append(expense)
            self.save_expenses()

            print("Expense added successfully!")

        except ValueError:
            print("Invalid given information. Please try again.")

    # Save expenses in CSV file
    def save_expenses(self):
        try:
            with open(FILE_NAME, "w", newline="") as file:
                fields = [
                    "Date", "Category",
                    "Description", "Amount"
                ]

                writer = csv.DictWriter(file, fieldnames=fields)
                writer.writeheader()
                writer.writerows(self.expenses)

        except OSError:
            print("Error saving expense file.")

    # View all expenses
    def view_expenses(self):
        if not self.expenses:
            print(" No expenses here")
            return

        print("\n========== ALL EXPENSES ==========")

        for expense in self.expenses:
            print(
                f"Date: {expense['Date']} | "
                f"Category: {expense['Category']} | "
                f"Description: {expense['Description']} | "
                f"Amount: Rs. {float(expense['Amount']):.2f}"
            )

    # Filter expenses by category
    def filter_category(self):
        category = input("Enter the category:").strip()

        found = [
            expense for expense in self.expenses
            if expense["Category"].lower() == category.lower()
        ]

        if found:
            for expense in found:
                print(expense)
        else:
            print("No epenses is avilable in this category.")

    # Calculate total expenses
    def total_expenses(self):
        total = sum(
            float(expense["Amount"])
            for expense in self.expenses
        )

        print(f"Total Expenses: Rs. {total:.2f}")

    # Generate summary report
    def summary_report(self):
        if not self.expenses:
            print("For this report no expenses is available")
            return

        amounts = [
            float(expense["Amount"])
            for expense in self.expenses
        ]

        total = sum(amounts)
        highest = max(self.expenses, key=lambda x: float(x["Amount"]))

        print("\n========== EXPENSE SUMMARY ==========")
        print("Total Entries:", len(self.expenses))
        print(f"Total Spent: Rs. {total:.2f}")

        print(
            f"Highest Expense: {highest['Category']} - "
            f"Rs. {float(highest['Amount']):.2f}"
        )

        print("\nCategory-wise Expenses:")

        categories = {}

        for expense in self.expenses:
            category = expense["Category"]
            amount = float(expense["Amount"])

            categories[category] = (
                categories.get(category, 0) + amount
            )

        for category, amount in categories.items():
            print(f"{category}: Rs. {amount:.2f}")


# Main program
tracker = ExpenseTracker()

while True:

    print("\n========== EXPENSE TRACKER ==========")
    print("1. Add New Expense")
    print("2. View All Expenses")
    print("3. Filter by Category")
    print("4. Calculate Total Expenses")
    print("5. Generate Summary Report")
    print("6. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        tracker.add_expense()

    elif choice == "2":
        tracker.view_expenses()

    elif choice == "3":
        tracker.filter_category()

    elif choice == "4":
        tracker.total_expenses()

    elif choice == "5":
        tracker.summary_report()

    elif choice == "6":
        print("Thank you for using the system")
        break

    else:
        print("Something gone wrong. Please try later!")
