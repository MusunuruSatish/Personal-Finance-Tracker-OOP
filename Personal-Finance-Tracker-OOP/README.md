# Personal Finance Tracker (OOP Based)

## Description
This project is a Personal Finance Tracker developed using Object-Oriented
Programming (OOP) principles in Python. The system allows users to manage
income, expenses, monthly budgets, and generate month-wise financial summaries.
The application demonstrates real-world financial operations using well-
structured classes and objects.

The project includes both a console-based interface and a simple web interface
built using Streamlit.

---

## Features
- Add income and expense transactions
- Categorize financial data
- Set and monitor monthly budget limits
- Generate monthly financial summaries
- Persistent storage using SQLite database
- Console-based and Streamlit-based user interfaces

---

## OOP Concepts Demonstrated
- **Encapsulation**: Private attributes with controlled access through methods
- **Abstraction**: Abstract base class for financial transactions
- **Inheritance**: Income and Expense classes derived from Transaction
- **Polymorphism**: Dynamic behavior using overridden methods

---

## Technologies Used
- Python
- SQLite
- Streamlit
- Object-Oriented Programming (OOP)

---

## Project Structure
Personal_Finance_Tracker_OOP/
├── account.py
├── app.py
├── budget.py
├── main.py
├── models.py
├── report.py
├── storage.py
├── utils.py
└── README.md

## How to Run
## Console Version
Run the application using the command line:
```bash
python main.py

Streamlit Web Application
Run the Streamlit-based web interface:
streamlit run app.py

Notes
The project focuses on clean and maintainable Object-Oriented design.
SQLite is used for lightweight and efficient data persistence.
The Streamlit interface provides a simple web-based interaction layer.
The system can be extended with charts, reports, or advanced analytics.

Conclusion
This project demonstrates sound knowledge of Python programming and core
Object-Oriented Programming concepts by modeling real-world personal finance
management in a structured, modular, and maintainable manner.
