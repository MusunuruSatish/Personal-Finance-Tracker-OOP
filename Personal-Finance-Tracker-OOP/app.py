import streamlit as st
from datetime import datetime

from account import Account
from budget import Budget
from models import Income, Expense
from report import ReportGenerator
from storage import initialize_db

# Initialize database
initialize_db()

st.title("Personal Finance Tracker")

# Maintain account in session
if "account" not in st.session_state:
    st.session_state.account = Account()

account = st.session_state.account

#  Budget Section 
st.sidebar.header("Monthly Budget")

budget_limit = st.sidebar.number_input(
    "Set budget limit",
    min_value=0.0,
    step=500.0
)

if budget_limit > 0:
    account.set_budget(Budget(budget_limit))

#  Add Transaction Section 
st.header("Add Transaction")

transaction_type = st.selectbox(
    "Transaction Type",
    ["Income", "Expense"]
)

amount = st.number_input(
    "Amount",
    min_value=0.0,
    step=100.0
)

category = st.text_input("Category")

if st.button("Add"):
    if amount > 0 and category.strip():
        date = datetime.now().strftime("%Y-%m-%d")

        if transaction_type == "Income":
            Income(amount, category, date).apply(account)
            st.success("Income added successfully.")
        else:
            Expense(amount, category, date).apply(account)
            st.success("Expense added successfully.")
    else:
        st.error("Please enter valid amount and category.")

# Monthly Summary Section 
st.header("Monthly Financial Summary")

year = st.number_input(
    "Year",
    min_value=2000,
    max_value=2100,
    value=datetime.now().year
)

month = st.number_input(
    "Month",
    min_value=1,
    max_value=12,
    value=datetime.now().month
)

if st.button("Generate Summary"):
    summary = ReportGenerator.generate_monthly_summary(
        account, int(year), int(month)
    )

    st.subheader("Summary")
    st.write(f"Total Income: ₹{summary['total_income']}")
    st.write(f"Total Expense: ₹{summary['total_expense']}")
    st.write(f"Remaining Balance: ₹{summary['remaining_balance']}")

    budget = account.get_budget()
    if budget:
        if budget.is_exceeded(summary["total_expense"]):
            st.warning("Budget Exceeded")
        else:
            st.success("Within Budget")
