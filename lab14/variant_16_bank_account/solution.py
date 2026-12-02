class BankAccount:
    """A simple bank account with deposit and withdrawal operations."""

    def __init__(self, balance=0):
        if type(balance) is not int or balance < 0:
            raise ValueError("Начальный остаток должен быть неотрицательным целым числом")
        self.balance = balance

    @staticmethod
    def _validate_amount(amount):
        # type(...) is int намеренно исключает bool.
        if type(amount) is not int or amount <= 0:
            raise ValueError("Сумма должна быть положительным целым числом")

    def deposit(self, amount):
        self._validate_amount(amount)
        self.balance += amount
        return self.balance

    def withdraw(self, amount):
        self._validate_amount(amount)
        if amount > self.balance:
            raise ValueError("Недостаточно средств")
        self.balance -= amount
        return self.balance
