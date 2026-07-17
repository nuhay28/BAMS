class accountRegistry:
    def __init__(self):
        # Dictionary to store accounts
        # Key = account number
        # Value = account object
        self.account={}

 # Add an account
    def add(self, account):
        self.accounts[account.account_number] = account

 # Find an account by account number
    def find(self, account_number):
        return self.accounts.get(account_number)

    # Return all accounts
    def list_all(self):
        return list(self.accounts.values())      
    





        