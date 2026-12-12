
import unittest
from bank_account import BankAccount


class TestBankAccount(unittest.TestCase):

    def setUp(self):
        self.account = BankAccount("Ali", 5000)

    def test_initial_values(self):
        self.assertEqual(self.account.owner, "Ali")
        self.assertEqual(self.account.balance, 5000)

    def test_deposit(self):
        self.account.deposit(2000)
        self.assertEqual(self.account.balance, 7000)

    def test_withdraw(self):
        self.account.withdraw(1000)
        self.assertEqual(self.account.balance, 4000)

    def test_negative_balance(self):
        with self.assertRaises(ValueError):
            self.account.balance = -500

    def test_zero_deposit(self):
        with self.assertRaises(ValueError):
            self.account.deposit(0)

    def test_insufficient_funds(self):
        with self.assertRaises(ValueError):
            self.account.withdraw(6000)

    def test_invalid_balance_type(self):
        with self.assertRaises(TypeError):
            self.account.balance = "500"


if __name__ == "__main__":
    unittest.main()
