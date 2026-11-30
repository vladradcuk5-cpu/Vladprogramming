
import csv
from datetime import datetime
from task1 import Money


class ExpenseBook:
    def __init__(self, expenses=None):
        self.expenses = expenses if expenses is not None else []

    def __len__(self):
        return len(self.expenses)

    def __contains__(self, category):
        return any(
            expense["category"] == category
            for expense in self.expenses
        )

    def __iter__(self):
        return iter(self.expenses)

    def __getitem__(self, index):
        return self.expenses[index]

    def __add__(self, other):
        if not isinstance(other, ExpenseBook):
            return NotImplemented
        return ExpenseBook(self.expenses + other.expenses)

    def __gt__(self, budget):
        if not isinstance(budget, Money):
            return NotImplemented

        total = sum(
            (expense["amount"] for expense in self.expenses),
            Money(0)
        )

        return total > budget

    def __str__(self):
        total = sum(
            (expense["amount"] for expense in self.expenses),
            Money(0)
        )
        return (
            f"Кількість витрат: {len(self)}\n"
            f"Загальна сума: {total}"
        )


expenses = []

with open("data/expenses.csv", "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file, delimiter=";")

    for row in reader:
        expenses.append({
            "date": datetime.strptime(row["date"], "%Y-%m-%d"),
            "category": row["category"],
            "amount": Money(float(row["amount"])),
            "comment": row["comment"]
        })


first_half = ExpenseBook([
    expense for expense in expenses
    if expense["date"].day <= 15
])

second_half = ExpenseBook([
    expense for expense in expenses
    if expense["date"].day > 15
])


book = first_half + second_half

print("Перша половина місяця:")
print(first_half)

print("\nДруга половина місяця:")
print(second_half)

print("\nОб'єднана книга:")
print(book)

print("\nКількість записів:", len(book))
print("Чи є категорія food:", "food" in book)
print("Перший запис:", book[0])

print("\nУсі витрати:")
for expense in book:
    print(
        expense["date"].strftime("%Y-%m-%d"),
        expense["category"],
        expense["amount"]
    )

budget = Money(1000)

total = sum(
    (expense["amount"] for expense in book),
    Money(0)
)

print("\nПеревірка бюджету:")
print("Місячний бюджет:", budget)
print("Загальні витрати:", total)

if book > budget:
    print("Бюджет перевищено!")
else:
    print("Витрати вкладаються у бюджет.")

print("Залишок бюджету:", budget - total)
