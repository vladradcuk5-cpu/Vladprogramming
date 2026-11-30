
from exporters import Exporter, HtmlExporter
from task2 import load_expenses


class IncompleteHtmlExporter(Exporter):
    def extension(self):
        return "html"


try:
    IncompleteHtmlExporter()
except TypeError as error:
    print("HTML error:", error)


def main():
    expenses = load_expenses("data/expenses.csv")

    exporter = HtmlExporter()
    path = exporter.target("report")

    exporter.export(expenses, path)

    print(f"saved: {path.name} ({len(expenses)} records)")


if __name__ == "__main__":
    main()
