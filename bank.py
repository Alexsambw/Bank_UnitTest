from hmac import compare_digest
from secrets import token_hex


class BankAccount:
    def __init__(self):
        self.__owner_token = token_hex(32)
        self.__balance = 0

    @classmethod
    def open(cls):
        account = cls()
        return account, account.__owner_token

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount, access_token=None):
        self.__check_access(access_token)
        self.__check_amount(amount)
        self.__balance += amount
        return self.__balance

    def withdraw(self, amount, access_token=None):
        self.__check_access(access_token)
        self.__check_amount(amount)
        if amount > self.__balance:
            raise ValueError("на счете недосаточно средств")
        self.__balance -= amount
        return self.__balance

    def __check_access(self, access_token):
        if (
            not isinstance(access_token, str)
            or not access_token.isascii()
            or not compare_digest(access_token, self.__owner_token)
        ):
            raise PermissionError("нужен ключ владельца счёта")

    @staticmethod
    def __check_amount(amount):
        if type(amount) is not int or amount <= 0:
            raise ValueError("Сумма должна быть целым и положительным числом")
