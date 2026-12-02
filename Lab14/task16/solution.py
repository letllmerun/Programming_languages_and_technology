class BankAccount:
    def __init__(self, balance=0):
        self._check(balance, allow_zero=True)
        self.balance = balance

    @staticmethod
    def _check(amount, allow_zero=False):
        bad_type = not isinstance(amount, int) or isinstance(amount, bool)
        if bad_type:
            raise ValueError("Invalid amount")
        low = amount < 0 if allow_zero else amount <= 0
        if low:
            raise ValueError("Invalid amount")

    def deposit(self, amount):
        self._check(amount)
        self.balance += amount

    def withdraw(self, amount):
        self._check(amount)
        if amount >= self.balance:  # дефект: должно быть >
            raise ValueError("Insufficient funds")
        self.balance -= amount