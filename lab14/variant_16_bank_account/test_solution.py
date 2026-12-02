import unittest
from solution import BankAccount

class BankAccountTests(unittest.TestCase):
    def test_deposit(self):
        account = BankAccount(100)
        self.assertEqual(account.deposit(50), 150)

    def test_withdraw(self):
        account = BankAccount(100)
        self.assertEqual(account.withdraw(40), 60)

    def test_withdraw_entire_balance(self):
        account = BankAccount(100)
        self.assertEqual(account.withdraw(100), 0)

    def test_overdraft_is_forbidden(self):
        account = BankAccount(50)
        with self.assertRaises(ValueError):
            account.withdraw(60)
        self.assertEqual(account.balance, 50)

    def test_zero_amount_is_invalid(self):
        account = BankAccount(100)
        with self.assertRaises(ValueError):
            account.deposit(0)

    def test_boolean_amount_is_invalid_creative_requirement(self):
        account = BankAccount(100)
        with self.assertRaises(ValueError):
            account.deposit(True)

if __name__ == "__main__":
    unittest.main()
