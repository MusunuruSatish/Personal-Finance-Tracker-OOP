class ReportGenerator:
    """
    Generates monthly financial summaries.
    """

    @staticmethod
    def generate_monthly_summary(account, year, month):
        total_income = 0.0
        total_expense = 0.0

        for transaction in account.get_transactions():
            t_year, t_month, _ = transaction.get_date().split("-")

            if int(t_year) == year and int(t_month) == month:
                effect = transaction.get_effect()
                if effect > 0:
                    total_income += effect
                else:
                    total_expense += abs(effect)

        remaining_balance = total_income - total_expense

        return {
            "total_income": total_income,
            "total_expense": total_expense,
            "remaining_balance": remaining_balance
        }
