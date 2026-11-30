# Юнит-тесты на Python

Юнит-тесты чёрного и белого ящика на примере банковской системы. Код находится в `bank.py` тесты - в `test_bank.py`.

Команды в `bash` cтроке для выполнения тестов:

```bash
python -m unittest -v test_bank
python -m unittest -v test_bank.BankAccountBlackBoxTests
python -m unittest -v test_bank.BankAccountWhiteBoxTests
```

Первая команда запускает все тесты, вторая чёрный ящик, третья белый.
