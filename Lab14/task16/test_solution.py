import unittest
from solution import BankAccount

class AccountTests(unittest.TestCase):
    def setUp(self):
        self.acc = BankAccount(100)

    def test_deposit(self):
        self.acc.deposit(50)
        self.assertEqual(self.acc.balance, 150)
    def test_withdraw_part(self):
        self.acc.withdraw(30)
        self.assertEqual(self.acc.balance, 70)
    def test_withdraw_all(self):
        self.acc.withdraw(100)
        self.assertEqual(self.acc.balance, 0)
    def test_deposit_then_withdraw_all(self):
        self.acc.deposit(50)
        self.acc.withdraw(150)
        self.assertEqual(self.acc.balance, 0)
    def test_overdraw(self):
        with self.assertRaises(ValueError):
            self.acc.withdraw(101)
    def test_negative_deposit(self):
        with self.assertRaises(ValueError):
            self.acc.deposit(-10)
    def test_zero_amount(self):
        with self.assertRaises(ValueError):
            self.acc.withdraw(0)

if __name__ == "__main__":
    unittest.main()