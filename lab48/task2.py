
import csv
from task1 import Money


items = []

with open("data/expenses.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file, delimiter=";")

    for row in reader:
        items.append(Money(float(row["amount"])))


sorted_items = sorted(items)

print("Витрати за зростанням:")
for item in sorted_items:
    print(item)


total = sum(items, Money(0))

print("\nЗагальна сума витрат:", total)


try:
    result = Money(10) + 5
    print(result)
except TypeError as error:
    print("\nПомилка:", error)
