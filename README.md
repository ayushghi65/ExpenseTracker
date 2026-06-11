# Expense Tracker

## Description
A complete expense tracker built in Python with OOP principles. Track your daily expenses by category  and get spending insights.

## Features
- Add expenses with date, description, amount, and category
- View all expenses
- Calculate total spending
- View spending breakdown by category
- Save and load expenses from CSV file
- Automatic date tracking (uses current date)
- Error handling for invalid inputs

## How to Use
1. Run the program: `python ExpenseTracker.py`
2. Choose option from menu:
   - 1: Add expense (enter description, amount, category)
   - 2: View all expenses
   - 3: See total spent
   - 4: See spending by category
   - 5: Exit

## Example
$ python ExpenseTracker.py
1.Add expense
2.View all expense
3.Total spent
4.Spent by category
5.Exit

1
Enter description: lunch
Enter amount: 250
Enter category: food


3
Your total expenditure is: 250


4
Expenses by category:
FOOD: 250


## File Format
Expenses are saved in `expense.csv`:
date,description,amount,category
2026-05-31,lunch,250,food
2026-05-31,taxi,100,transport

## Technologies Used
- Python
- File handling (CSV)
- Object-Oriented Programming (OOP)
- Datetime library
- Dictionary and list data structures

## Data Structure
Each expense is stored as:
```python
{
    "date": "2026-05-31",
    "description": "lunch",
    "amount": 250,
    "category": "food"
}
```

## Author
Ayus

## Date
2026
