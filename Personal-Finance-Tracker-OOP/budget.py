class Budget:
    """
    Represents a monthly budget limit.
    """

    def __init__(self, monthly_limit):
        self.__monthly_limit = monthly_limit

    def get_limit(self):
        return self.__monthly_limit

    def is_exceeded(self, total_expense):
        """
        Checks whether the expense exceeds the budget.
        """
        return total_expense > self.__monthly_limit
