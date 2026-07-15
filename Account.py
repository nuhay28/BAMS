class Account:
    def __init__(self, account_number, account_holder, balance=0):
        self.account_number = account_number
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            return True
        return False

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            return True
        return False

    def get_balance(self):
        return self.balance

    def __str__(self):
        return f"Account Number: {self.account_number}, Holder: {self.account_holder}, Balance: {self.balance}"


class savingAccount(Account):
    def add_interest(self):
        interest = self.balance * self.interest_rate
        self.balance += interest
        return interest

    def __str__(self):
        return f"savingAccount - {super().__str__()}, Interest Rate: {self.interest_rate * 100}%"


class currentAccount(Account):
    def __init__(self, account_number, account_holder, balance=0, overdraft_limit=0):
        super().__init__(account_number, account_holder, balance)
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount):
        if 0 < amount <= (self.balance + self.overdraft_limit):
            self.balance -= amount
            return True
        return False

    def __str__(self):
        return f"Current Account - {super().__str__()}, Overdraft Limit: {self.overdraft_limit}"


class bankConfig:
    _instance=None
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(bankConfig, cls).__new__(cls)
            cls._instance.interest_rate = 0.02  # Default interest rate
        return cls._instance
    bankConfig() is bankConfig()
    acc1= bankConfig()

class accountFactory:
    staticmethod
    def create