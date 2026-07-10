# 💰 Personal Finance Tracker

A beautiful, light-weight, and secure **Personal Finance Tracker** built with **Django** and styled with a modern custom theme. This web application helps users manage their income, track expenses, view overall financial balances in real-time, and download professional monthly PDF transaction reports.

---

## 🚀 Key Features

*   **Financial Dashboard**: Get a quick overview of your Total Income, Total Expenses, and Net Balance (in INR ₹).
*   **Income Management**: Log your income sources, amounts, and dates to see where your money comes from.
*   **Expense Management**: Categorize your spendings, record costs, and stay on top of your financial habits.
*   **Monthly Filtering**: Automatically displays transactions for the current month so your dashboard stays clean and focused.
*   **PDF Report Generation**: Generate and download a styled PDF statement of all transactions for any specific month.
*   **Secure Authentication**: Built-in registration, login, and logout capabilities to keep financial data private and secure.

---

## 🛠️ Tech Stack

*   **Backend Framework**: Python & [Django 5.x](https://docs.djangoproject.com/en/5.2/)
*   **Database**: SQLite (Pre-configured for local setup)
*   **Styling & UI**: Custom CSS (`style.css`) with clean typography, polished input fields, and hover micro-animations.
*   **PDF Generation**: [ReportLab](https://www.reportlab.com/)
---

# Getting Started & Installation
Follow these steps to set up the project on your local machine:

# 1. Prerequisites
Make sure you have Python 3.10+ installed on your system.

# 2. Navigate to the Project Root
Open your terminal and navigate to the project directory:
```bash
cd Personal_finance_tracker
```

# 3. Set Up Virtual Environment (Recommended)
Create a Python virtual environment to manage dependencies locally:
```bash
python -m venv venv
```

# Activate the virtual environment:
Windows (PowerShell):
powershell
.\venv\Scripts\Activate.ps1
Windows (CMD):
cmd
.\venv\Scripts\activate.bat

# 4. Install Dependencies
Install all required libraries using the provided requirements.txt:
```bash
pip install -r requirements.txt
```

# 5. Apply Migrations
Set up your SQLite database tables:
```bash
python manage.py migrate
```

# 6. Run the Development Server
Start the Django local development server:
```bash
python manage.py runserver
```

Once running, open your web browser and visit: http://127.0.0.1:8000/
