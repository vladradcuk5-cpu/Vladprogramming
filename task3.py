
import csv


class Expense:
    def __init__(self, date, category, amount):
        self.date = date
        self.category = category
        self.amount = float(amount)

    def monthly_cost(self):
        return self.amount


class RecurringExpense(Expense):
    def __init__(self, date, category, amount, times_per_month):
        super().__init__(date, category, amount)
        self.times_per_month = times_per_month

    def monthly_cost(self):
        return self.amount * self.times_per_month


class SharedExpense(Expense):
    def __init__(self, date, category, amount, people):
        super().__init__(date, category, amount)
        self.people = people

    def monthly_cost(self):
        return self.amount / self.people


class YearlyExpense(Expense):
    def monthly_cost(self):
        return self.amount / 12


expenses = []

with open("data/expenses.csv", "r", encoding="utf-8-sig") as file:
    lines = (line for line in file if line.strip())
    reader = csv.DictReader(lines, delimiter=";")

    for row in reader:
        if row["category"] == "Transport":
            expenses.append(
                RecurringExpense(
                    row["date"], row["category"], row["amount"], 10
                )
            )
        elif row["category"] == "Food":
            expenses.append(
                SharedExpense(
                    row["date"], row["category"], row["amount"], 2
                )
            )

expenses.extend([
    RecurringExpense("2026-11-01", "Mobile", 150, 1),
    RecurringExpense("2026-11-01", "Transport", 20, 20),
    SharedExpense("2026-11-01", "Rent", 6000, 2),
    SharedExpense("2026-11-01", "Utilities", 800, 2),
    YearlyExpense("2026-11-01", "Yearly subscription", 1200)
])

total = 0

print("Monthly expenses:")

for expense in expenses:
    cost = expense.monthly_cost()
    total += cost
    print(f"{expense.category}: {cost:.2f} UAH")

print(f"\nTotal monthly cost: {total:.2f} UAH")
