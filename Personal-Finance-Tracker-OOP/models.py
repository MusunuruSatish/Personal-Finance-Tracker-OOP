from abc import ABC, abstractmethod


class Transaction(ABC):
    """
    Abstract base class for all financial transactions.
    """

    def __init__(self, amount, category, date):
        self.__amount = amount
        self.__category = category
        self.__date = date

    def get_amount(self):
        return self.__amount

    def get_category(self):
        return self.__category

    def get_date(self):
        return self.__date

    @abstractmethod
    def get_effect(self):
        """
        Defines how the transaction affects account balance.
        """
        pass

    def apply(self, account):
        """
        Apply transaction effect to the account.
        """
        account.update_balance(self.get_effect())
        account.store_transaction(self)


class Income(Transaction):
    """
    Represents income added to the account.
    """

    def get_effect(self):
        return self.get_amount()


class Expense(Transaction):
    """
    Represents expense deducted from the account.
    """

    def get_effect(self):
        return -self.get_amount()
