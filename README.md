# personal-expense-tracker
A Python command-line expense tracker with CSV-based storage, spending summaries, and input validation.

# Personal Expense Tracker

A command-line expense tracking application built with Python. Users can record expenses, track their spending, and view summaries by category. Expense data is saved locally using CSV files, allowing information to persist between sessions.

## Features

- **Add Expenses:** Record expenses with a name, amount, and category.
- **View Expenses:** Display all recorded expenses in a numbered list.
- **Total Spending:** Calculate the total amount spent.
- **Category Summaries:** View spending totals grouped by category.
- **Persistent Storage:** Save and load expense data using CSV files.
- **Input Validation:** Handle invalid menu selections, nonpositive amounts, and empty fields.
- **Clear Expenses:** Delete all recorded expenses after user confirmation.

## Technologies Used

- Python 3
- CSV module
- Math module
- File I/O
- Lists and dictionaries

No external libraries are required.

## Getting Started

### Prerequisites

- Python 3 installed on your computer

### Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/Aarush-ai288/personal-expense-tracker.git
   ```

2. Navigate to the project directory:

   ```bash
   cd personal-expense-tracker
   ```

3. Run the application:

   ```bash
   python expense_tracker.py
   ```

## Usage

When the application starts, the following menu appears:

```text
===== EXPENSE TRACKER =====

1. Add an expense
2. View all expenses
3. View total spending
4. View spending by category
5. Exit
6. Clear all expenses
```

### Example: Adding an Expense

```text
Your Selection: 1
Expense name: Chipotle
Expense amount: 12.50
Category: Food

Expense added successfully!
```

### Example: Viewing Expenses

```text
===== ALL EXPENSES =====

1. Chipotle | $12.50 | Food
2. Uber | $18.00 | Transport
3. Coffee | $5.50 | Food
```

### Example: Spending by Category

```text
===== SPENDING BY CATEGORY =====

Food: $18.00
Transport: $18.00
```

## Data Storage

Expenses are stored locally in `expenses.csv`.

Each expense contains three fields:

- Name
- Amount
- Category

The CSV file is created automatically when an expense is added. Existing expenses are loaded when the application starts.

## Project Structure

```text
personal-expense-tracker/
├── personal_expense_tracker.py
├── README.md
└── .gitignore
```

## Future Improvements

- Delete individual expenses
- Edit existing expenses
- Filter expenses by date
- Generate monthly spending reports
- Visualize spending patterns

## About

This project was developed to strengthen my understanding of Python programming, data structures, file handling, and exception handling through building a practical application.
