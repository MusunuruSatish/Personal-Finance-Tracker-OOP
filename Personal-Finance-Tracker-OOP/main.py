from datetime import datetime

from account import Account
from budget import Budget
from models import Income, Expense
from report import ReportGenerator
from storage import initialize_db
from utils import get_positive_float, get_non_empty_string


def main():
    # Initialize database
    initialize_db()

    # Create account
    account = Account()

    # Set monthly budget
    budget_limit = get_positive_float("Set monthly budget limit: ")
    account.set_budget(Budget(budget_limit))

    while True:
        print("\n       PERSONAL FINANCE TRACKER     ")
        print("1. Add Income")
        print("2. Add Expense")
        print("3. View Monthly Financial Summary")
        print("4. Exit")

        choice = input("Enter your choice : ").strip()

        if choice == "1":
            amount = get_positive_float("Enter income amount: ")
            category = get_non_empty_string("Enter income category: ")
            date = datetime.now().strftime("%Y-%m-%d")

            Income(amount, category, date).apply(account)
            print("Income added successfully.")

        elif choice == "2":
            amount = get_positive_float("Enter expense amount: ")
            category = get_non_empty_string("Enter expense category: ")
            date = datetime.now().strftime("%Y-%m-%d")

            Expense(amount, category, date).apply(account)
            print("Expense added successfully.")

        elif choice == "3":
            year = int(input("Enter year (YYYY): "))
            month = int(input("Enter month (1-12): "))

            summary = ReportGenerator.generate_monthly_summary(
                account, year, month
            )

            print("\n            MONTHLY FINANCIAL SUMMARY               ")
            print(f"Total Income      : ₹{summary['total_income']}")
            print(f"Total Expense     : ₹{summary['total_expense']}")
            print(f"Remaining Balance : ₹{summary['remaining_balance']}")

            budget = account.get_budget()
            if budget.is_exceeded(summary["total_expense"]):
                print("Budget Status     : Exceeded")
            else:
                print("Budget Status     : Within Limit")

        elif choice == "4":
            print("Exiting application.")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
