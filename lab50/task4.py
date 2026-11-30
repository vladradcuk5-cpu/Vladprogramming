
import sys

from task2 import load_expenses
from exporters import (
    CsvExporter,
    JsonExporter,
    TxtExporter,
    HtmlExporter
)


def main():
    exporters = {
        "csv": CsvExporter(),
        "json": JsonExporter(),
        "txt": TxtExporter(),
        "html": HtmlExporter()
    }

    if len(sys.argv) != 2 or sys.argv[1] not in exporters:
        print("Unknown format.")
        print("Available formats:", ", ".join(exporters))
        return 2

    expenses = load_expenses("data/expenses.csv")

    exporter = exporters[sys.argv[1]]
    path = exporter.target("report")

    exporter.export(expenses, path)

    print("Vlad Radchuk, IT-32")
    print(f"saved: {path.name} ({len(expenses)} records)")

    return 0


if __name__ == "__main__":
    sys.exit(main())
