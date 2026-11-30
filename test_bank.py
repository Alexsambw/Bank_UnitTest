import unittest

from bank import BankAccount


class BankAccountBlackBoxTests(unittest.TestCase):
    def setUp(self):
        self.account, self.key = BankAccount.open()

    def test_new_balance(self):
        self.assertEqual(self.account.balance, 0)

    def test_deposit(self):
        self.account.deposit(1000, self.key)
        self.assertEqual(self.account.balance, 1000)

    def test_withdraw(self):
        self.account.deposit(1000, self.key)
        self.account.withdraw(300, self.key)
        self.assertEqual(self.account.balance, 700)

    def test_withdraw_all(self):
        self.account.deposit(1000, self.key)
        self.account.withdraw(1000, self.key)
        self.assertEqual(self.account.balance, 0)

    def test_not_enough_money(self):
        self.account.deposit(1000, self.key)

        with self.assertRaises(ValueError):
            self.account.withdraw(1001, self.key)

        self.assertEqual(self.account.balance, 1000)

    def test_withdraw_no_key(self):
        self.account.deposit(1000, self.key)

        with self.assertRaises(PermissionError):
            self.account.withdraw(300)

        self.assertEqual(self.account.balance, 1000)

    def test_withdraw_foreign_key(self):
        self.account.deposit(1000, self.key)
        _, other_key = BankAccount.open()

        with self.assertRaises(PermissionError):
            self.account.withdraw(300, other_key)

        self.assertEqual(self.account.balance, 1000)

    def test_deposit_wrong_key(self):
        with self.assertRaises(PermissionError):
            self.account.deposit(1000, "wrong-key")

        self.assertEqual(self.account.balance, 0)

    def test_balance_read_only(self):
        with self.assertRaises(AttributeError):
            self.account.balance = 1000

        self.assertEqual(self.account.balance, 0)


class BankAccountWhiteBoxTests(unittest.TestCase):
    def setUp(self):
        self.account, self.key = BankAccount.open()

    def test_deposit_updates_field(self):
        self.account.deposit(1000, self.key)
        self.assertEqual(self.account._BankAccount__balance, 1000)

    def test_withdraw_updates_field(self):
        self.account.deposit(1000, self.key)
        self.account.withdraw(300, self.key)
        self.assertEqual(self.account._BankAccount__balance, 700)

    def test_rejected_withdraw_keeps_field(self):
        self.account.deposit(1000, self.key)

        with self.assertRaises(ValueError):
            self.account.withdraw(1001, self.key)

        self.assertEqual(self.account._BankAccount__balance, 1000)

    def test_zero_amount(self):
        with self.assertRaises(ValueError):
            self.account.deposit(0, self.key)

    def test_negative_amount(self):
        with self.assertRaises(ValueError):
            self.account.withdraw(-100, self.key)

    def test_float_amount(self):
        with self.assertRaises(ValueError):
            self.account.deposit(10.5, self.key)

    def test_access_checked_first(self):
        with self.assertRaises(PermissionError):
            self.account.withdraw(-100, "неверный ключ")
