from models import Income, Expense
from storage import save_transaction


class Account:
    """
    Stores account balance, transactions, and budget.
    """

    def __init__(self):
        self.__balance = 0.0
        self.__transactions = []
        self.__budget = None

    def set_budget(self, budget):
        self.__budget = budget

    def get_budget(self):
        return self.__budget

    def update_balance(self, amount):
        self.__balance += amount

    def store_transaction(self, transaction):
        """
        Stores transaction in memory and database.
        """
        self.__transactions.append(transaction)

        # Save transaction to database
        if isinstance(transaction, Income):
            save_transaction(transaction, "income")
        elif isinstance(transaction, Expense):
            save_transaction(transaction, "expense")

    def get_balance(self):
        return self.__balance

    def get_transactions(self):
        return list(self.__transactions)
