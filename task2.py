
import csv
from datetime import datetime


class Expense:
    def __init__(self, date, category, amount, comment=""):
        self.date = date
        self.category = category
        self.amount = float(amount)
        self.comment = comment

    @staticmethod
    def is_valid_date(date):
        try:
            datetime.strptime(date, "%Y-%m-%d")
            return True
        except ValueError:
            return False

    @staticmethod
    def is_valid_amount(amount):
        try:
            return float(amount) > 0
        except (ValueError, TypeError):
            return False

    @classmethod
    def from_csv_line(cls, line):
        date, category, amount, comment = line

        if not cls.is_valid_date(date):
            raise ValueError("Некоректна дата")

        if not cls.is_valid_amount(amount):
            raise ValueError("Некоректна сума")

        return cls(date, category, amount, comment)

    def __str__(self):
        return (
            f"{self.date} | {self.category} | "
            f"{self.amount:.2f} UAH | {self.comment}"
        )


def load_csv(filename):
    expenses = []

    with open(filename, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.reader(file, delimiter=";")

        for line in reader:
            if not line or not line[0].strip():
                continue

            if line[0].strip().lower() == "date":
                continue

            if len(line) < 4:
                print(f"Пропущено рядок: {line}")
                continue

            try:
                expense = Expense.from_csv_line(line)
                expenses.append(expense)
            except ValueError as error:
                print(f"Пропущено рядок {line}: {error}")

    return expenses


if __name__ == "__main__":
    expenses = load_csv("data/expenses.csv")

    print("КОРЕКТНІ ВИТРАТИ:")
    for expense in expenses:
        print(expense)

    print(f"\nУсього коректних записів: {len(expenses)}")
