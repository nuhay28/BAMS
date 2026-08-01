class Account:
    def __init__(self, account_number, account_holder, balance=0):
        self.account_number = account_number
        self.account_holder = account_holder
        self.balance = balance
        self.history = []
        self.observers = []

    def subscribe(self, observer):
        self.observers.append(observer)

    def notify(self, message):
        for observer in self.observers:
            observer.update(message)

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            self.history.append(("deposit", amount))
            self.notify("Deposit successful")
            return True
        return False

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            self.history.append(("withdraw", amount))
            self.notify("Withdrawal successful")
            return True
        return False

    def get_balance(self):
        return self.balance

    def __str__(self):
        return f"Account Number: {self.account_number}, Holder: {self.account_holder}, Balance: {self.balance}"

    def undo_last(self):
        if not self.history:
            print("No transaction to undo.")
            return

        transaction, amount = self.history.pop()

        if transaction == "deposit":
            self.balance -= amount
        elif transaction == "withdraw":
            self.balance += amount

        print(f"Undid {transaction} of {amount}")


class savingAccount(Account):
    def add_interest(self):
        interest = self.balance * self.interest_rate
        self.balance += interest
        return interest

    def __str__(self):
        return f"Saving Account - {super().__str__()}, Interest Rate: {self.interest_rate * 100}%"


class currentAccount(Account):
    def __init__(self, account_number, account_holder, balance=0, overdraft_limit=0):
        super().__init__(account_number, account_holder, balance)
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount):
        if 0 < amount <= (self.balance + self.overdraft_limit):
            self.balance -= amount
            self.history.append(("withdraw", amount))
            self.notify("Withdrawal successful")
            return True
        return False

    def __str__(self):
        return f"Current Account - {super().__str__()}, Overdraft Limit: {self.overdraft_limit}"


class bankConfig:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(bankConfig, cls).__new__(cls)
            cls._instance.interest_rate = 0.02
        return cls._instance


class accountFactory:
    @staticmethod
    def create_account(account_type, account_number, account_holder, balance=0, overdraft_limit=0):
        if account_type == "saving":
            account = savingAccount(account_number, account_holder, balance)
            account.interest_rate = bankConfig().interest_rate
            return account

        elif account_type == "current":
            return currentAccount(
                account_number,
                account_holder,
                balance,
                overdraft_limit,
            )

        else:
            raise ValueError("Invalid account type.")


class SMSAlert:
    def update(self, message):
        print("SMS:", message)


from Registry import accountRegistry

registry = accountRegistry()

acc1 = accountFactory.create_account("saving", "1001", "Abebe", 1500)
acc2 = accountFactory.create_account("current", "1002", "Bekele", 2000, 500)

sms = SMSAlert()

acc1.subscribe(sms)
acc2.subscribe(sms)

registry.add(acc1)
registry.add(acc2)

print(registry.find("1001"))
print()

for account in registry.list_all():
    print(account)
