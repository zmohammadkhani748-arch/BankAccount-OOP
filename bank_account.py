class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError("Balance must be a number.")
        if value < 0:
            raise ValueError("Balance cannot be negative.")
        self._balance = value

    def deposit(self, amount):
        self._validate_amount(amount)
        self.balance += amount
        return self.balance

    def withdraw(self, amount):
        self._validate_amount(amount)
        if amount > self.balance:
            raise ValueError("Insufficient funds.")
        self.balance -= amount
        return self.balance

    @staticmethod
    def _validate_amount(amount):
        if isinstance(amount, bool) or not isinstance(amount, (int, float)):
            raise TypeError("Amount must be a number.")
        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")


def main():
    account = BankAccount("Ali", 5000)

    print("Owner:", account.owner)
    print("Initial balance:", account.balance)

    account.deposit(2000)
    print("After deposit:", account.balance)

    account.withdraw(1000)
    print("After withdrawal:", account.balance)

    try:
        account.balance = -500
    except ValueError as error:
        print("Error:", error)


if __name__ == "__main__":
    main()
