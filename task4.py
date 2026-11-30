
class Expense:
    def __init__(self, category, amount):
        self.category = category
        self.amount = float(amount)

    def balance_change(self):
        return -self.amount


class Income:
    def __init__(self, source, amount):
        self.source = source
        self.amount = float(amount)

    def balance_change(self):
        return self.amount


class Transfer:
    def __init__(self, description, amount):
        self.description = description
        self.amount = float(amount)

    def balance_change(self):
        return 0


if __name__ == "__main__":
    operations = [
        Income("Стипендія (приклад)", 4000),
        Expense("Food", 2110),
        Expense("Transport", 360),
        Expense("Entertainment", 350),
        Expense("Education", 350),
        Transfer("Переказ між рахунками", 500)
    ]

    balance = 0

    print("ФІНАНСОВІ ОПЕРАЦІЇ:")
    for operation in operations:
        change = operation.balance_change()
        balance += change

        print(
            f"{operation.__class__.__name__}: "
            f"зміна балансу {change:.2f} UAH"
        )

    print(f"\nПІДСУМКОВИЙ БАЛАНС: {balance:.2f} UAH")
