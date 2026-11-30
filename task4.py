
import csv

class Expense:
    def __init__(self, date, category, amount, comment):
        self.date = date
        self.category = category
        self.amount = float(amount)
        self.comment = comment

    def describe(self):
        return f"{self.date} {self.category} {self.amount:.2f} ({self.comment})"

class ExpenseBook:
    def __init__(self):
        self.expenses = []

    def add(self, expense):
        self.expenses.append(expense)

    def total(self):
        return sum(expense.amount for expense in self.expenses)

    def by_category(self, category):
        return sum(
            expense.amount
            for expense in self.expenses
            if expense.category == category
        )

    def top(self, n):
        return sorted(
            self.expenses,
            key=lambda expense: expense.amount,
            reverse=True
        )[:n]

book = ExpenseBook()

with open("data/expenses.csv", "r", encoding="utf-8-sig") as file:
    lines = (line for line in file if line.strip())
    reader = csv.DictReader(lines, delimiter=";")

    for row in reader:
        expense = Expense(
            row["date"],
            row["category"],
            row["amount"],
            row["description"]
        )
        book.add(expense)

print("Total expenses:", book.total(), "UAH")
print("Number of expenses:", len(book.expenses))

print("\nExpenses by category:")

categories = ["Food", "Transport", "Entertainment", "Education"]

for category in categories:
    print(f"{category}: {book.by_category(category):.2f} UAH")

print("\nTop 3 expenses:")

for expense in book.top(3):
    print(expense.describe())
