class AccountService:
    def __init__(self, repo):
        self.repo = repo

    def create_account(self, account_name, initial_balance=0.0):
        name = account_name.strip()
        if not name:
            raise ValueError("Account name is required.")
        if initial_balance < 0:
            raise ValueError("Initial balance cannot be negative.")
        return self.repo.create_account(name, initial_balance)

    def get_account(self, account_id):
        account = self.repo.get_account(account_id)
        if account is None:
            raise LookupError(f"Account {account_id} not found.")
        return account

    def deposit(self, account_id, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        account = self.get_account(account_id)
        return self.repo.update_balance(account_id, account["balance"] + amount)

    def withdraw(self, account_id, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        account = self.get_account(account_id)
        if account["balance"] < amount:
            raise ValueError("Insufficient balance.")
        return self.repo.update_balance(account_id, account["balance"] - amount)