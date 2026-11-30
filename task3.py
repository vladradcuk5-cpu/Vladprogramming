
import json


class Expense:
    currency = "UAH"
    count = 0

    def __init__(self, date, category, amount, comment=""):
        self.date = date
        self.category = category
        self.amount = float(amount)
        self.comment = comment
        Expense.count += 1

    @classmethod
    def set_currency(cls, code):
        cls.currency = code

    def __str__(self):
        return (
            f"{self.date} | {self.category} | "
            f"{self.amount:.2f} {self.currency} | {self.comment}"
        )


def load_expenses(filename):
    with open(filename, "r", encoding="utf-8") as file:
        data = json.load(file)

    return [
        Expense(
            item["date"],
            item["category"],
            item["amount"],
            item.get("comment", "")
        )
        for item in data
    ]


if __name__ == "__main__":
    expenses = load_expenses("data/expenses.json")

    print("ВИТРАТИ У ПОЧАТКОВІЙ ВАЛЮТІ:")
    for expense in expenses:
        print(expense)

    print(f"\nКількість створених об'єктів: {Expense.count}")

    Expense.set_currency("USD")

    print("\nВИТРАТИ ПІСЛЯ ЗМІНИ ВАЛЮТИ:")
    for expense in expenses:
        print(expense)

    print(f"\nПоточна валюта класу: {Expense.currency}")
