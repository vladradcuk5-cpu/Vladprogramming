
import csv

class Expense:
    def __init__(self, date, category, amount, comment):
        self.date = date
        self.category = category
        self.amount = float(amount)
        self.comment = comment

    def is_big(self, limit):
        return self.amount > limit

    def describe(self):
        return f"{self.date} {self.category} {self.amount:.2f} ({self.comment})"

expenses = []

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
        expenses.append(expense)

print("Total expenses:", len(expenses))

limit = 300

print(f"\nLarge expenses (over {limit} UAH):")

for expense in expenses:
    if expense.is_big(limit):
        print(expense.describe())