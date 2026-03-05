from datetime import date

class Expense():
    def __init__(self, amount, category, expense_date=None):
        self.amount = amount
        self.category = category
        self.date = expense_date if expense_date is not None else date.today()

    def __str__(self):
        return f"Expense(amount={self.amount}, category='{self.category}', date='{self.date}')"
    
class Budget():
    def __init__(self, limit, expenses=None):
        self.limit = limit
        self.expenses = expenses if expenses is not None else []
    
    def add_expense(self, expense):
        self.expenses.append(expense)

    def total_expenses(self):
        return sum(expense.amount for expense in self.expenses)
    
    def average_expense(self):
        if len(self.expenses) == 0:
            return 0
        return self.total_expenses() / len(self.expenses)
    
    def is_limit_exceeded(self):
        return self.total_expenses() > self.limit