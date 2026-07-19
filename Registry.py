class accountRegistry:
    def __init__(self):
        # Dictionary to store accounts
        # Key = account number
        # Value = account object
        self.accounts = {}

 # Add an account
    def add(self, account):
        self.accounts[account.account_number] = account

 # Find an account by account number
    def find(self, account_number):
        return self.accounts.get(account_number)

    # Return all accounts
    def list_all(self):
        return list(self.accounts.values())
                
    def top_by_balance(self, n):
        sorted_accounts = sorted(
            self.accounts.values(),
            key=lambda account: account.balance,
            reverse=True
    )

        return sorted_accounts[:n]

    
    def get_sorted_accounts(self):
        return sorted(
        self.accounts.values(),
        key=lambda account: account.account_number
    )


    def find_by_number(self, account_number):
        accounts = self.get_sorted_accounts()

        left = 0
        right = len(accounts) - 1

        while left <= right:
            mid = (left + right) // 2

            if accounts[mid].account_number == account_number:
                return accounts[mid]

            elif accounts[mid].account_number < account_number:
                left = mid + 1

            else:
                right = mid - 1

        return None


    def recursive_total_transactions(self, history, index=0):
        if index == len(history):
            return 0

        transaction, amount = history[index]

        return amount + self.recursive_total_transactions(history, index + 1)

    

        