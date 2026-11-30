
import csv

from expense import Expense
from exporters import CsvExporter, JsonExporter, TxtExporter


def load_expenses(path):
    expenses = []

    with open(path, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file, delimiter=";")

        for row in reader:
            expenses.append(Expense.from_dict(row))

    return expenses


def main():
    expenses = load_expenses("data/expenses.csv")

    print("Vlad Radchuk, IT-32")

    exporters = [
        CsvExporter(),
        JsonExporter(),
        TxtExporter()
    ]

    for exporter in exporters:
        path = exporter.target("report")
        exporter.export(expenses, path)

        print(f"saved: {path.name} ({len(expenses)} records)")


if __name__ == "__main__":
    main()
