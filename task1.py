
import csv
import json


class Expense:
    def __init__(self, date, category, amount, comment=""):
        self.date = date
        self.category = category
        self.amount = float(amount)
        self.comment = comment

    @classmethod
    def from_csv_line(cls, line):
        return cls(line[0], line[1], line[2], line[3])

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["date"],
            data["category"],
            data["amount"],
            data.get("comment", "")
        )

    @classmethod
    def from_input(cls):
        date = input("Дата (YYYY-MM-DD): ")
        category = input("Категорія: ")
        amount = float(input("Сума: "))
        comment = input("Коментар: ")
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

        next(reader, None)  # Пропускаємо заголовок

        for line in reader:
            if len(line) >= 4:
                expenses.append(Expense.from_csv_line(line))

    return expenses


def load_json(filename):
    with open(filename, "r", encoding="utf-8") as file:
        data = json.load(file)

    return [Expense.from_dict(item) for item in data]


if __name__ == "__main__":
    csv_expenses = load_csv("data/expenses.csv")
    json_expenses = load_json("data/expenses.json")

    print("ВИТРАТИ З CSV:")
    for expense in csv_expenses:
        print(expense)

    print("\nВИТРАТИ З JSON:")
    for expense in json_expenses:
        print(expense)

    print("\nПОРІВНЯННЯ:")
    print(f"Кількість записів CSV: {len(csv_expenses)}")
    print(f"Кількість записів JSON: {len(json_expenses)}")

    if len(csv_expenses) == len(json_expenses):
        print("Кількість записів збігається.")
    else:
        print("Кількість записів відрізняється.")
