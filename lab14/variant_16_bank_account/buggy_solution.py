class BankAccount:
    def __init__(self, balance=0):
        self.balance = balance

    def withdraw(self, amount):
        # Исходный дефект: отсутствует проверка достаточности средств.
        self.balance -= amount
        return self.balance
