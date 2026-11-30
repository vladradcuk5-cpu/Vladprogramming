
from abc import ABC, abstractmethod
from pathlib import Path
import csv
import json
from html import escape


class Exporter(ABC):
    @abstractmethod
    def export(self, expenses, path):
        """Write expenses to the file at path."""

    def target(self, name):
        return Path(f"{name}.{self.extension()}")

    @abstractmethod
    def extension(self):
        """Return file extension without dot."""


class CsvExporter(Exporter):
    def extension(self):
        return "csv"

    def export(self, expenses, path):
        with open(path, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file, delimiter=";")
            writer.writerow(["date", "category", "amount", "comment"])

            for expense in expenses:
                writer.writerow([
                    expense.date,
                    expense.category,
                    f"{expense.amount:.2f}",
                    expense.comment
                ])


class JsonExporter(Exporter):
    def extension(self):
        return "json"

    def export(self, expenses, path):
        data = [
            {
                "date": expense.date,
                "category": expense.category,
                "amount": expense.amount,
                "comment": expense.comment
            }
            for expense in expenses
        ]

        with open(path, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)


class TxtExporter(Exporter):
    def extension(self):
        return "txt"

    def export(self, expenses, path):
        headers = ["Date", "Category", "Amount", "Comment"]

        rows = [
            [
                expense.date,
                expense.category,
                f"{expense.amount:.2f}",
                expense.comment
            ]
            for expense in expenses
        ]

        widths = [
            max([len(headers[i])] + [len(row[i]) for row in rows])
            for i in range(len(headers))
        ]

        with open(path, "w", encoding="utf-8") as file:
            line = "+".join("-" * (width + 2) for width in widths)

            file.write(line + "\n")
            file.write(
                "|".join(
                    f" {headers[i]:<{widths[i]}} "
                    for i in range(len(headers))
                ) + "\n"
            )
            file.write(line + "\n")

            for row in rows:
                file.write(
                    "|".join(
                        f" {row[i]:<{widths[i]}} "
                        for i in range(len(headers))
                    ) + "\n"
                )

            file.write(line + "\n")


class HtmlExporter(Exporter):
    def extension(self):
        return "html"

    def export(self, expenses, path):
        with open(path, "w", encoding="utf-8") as file:
            file.write("""
<!DOCTYPE html>
<html lang="uk">
<head>
    <meta charset="UTF-8">
    <title>Звіт витрат</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            margin: 30px;
        }
        table {
            border-collapse: collapse;
            width: 100%;
        }
        th, td {
            border: 1px solid #999;
            padding: 10px;
            text-align: left;
        }
        th {
            background-color: #eeeeee;
        }
    </style>
</head>
<body>
    <h1>Звіт витрат — Vlad Radchuk, IT-32</h1>
    <table>
        <tr>
            <th>Дата</th>
            <th>Категорія</th>
            <th>Сума (UAH)</th>
            <th>Коментар</th>
        </tr>
""")

            for expense in expenses:
                file.write(
                    "<tr>"
                    f"<td>{escape(expense.date)}</td>"
                    f"<td>{escape(expense.category)}</td>"
                    f"<td>{expense.amount:.2f}</td>"
                    f"<td>{escape(expense.comment)}</td>"
                    "</tr>\n"
                )

            file.write("""
    </table>
</body>
</html>
""")
