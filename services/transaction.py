class TransactionTransferService:
    def __init__(self, account_service, tx_repo):
        self.account_service = account_service
        self.tx_repo = tx_repo

    def make_transaction(self, from_account_id, to_account_id, amount):
        if from_account_id == to_account_id:
            raise ValueError("Source and destination accounts must be different.")
        if amount <= 0:
            raise ValueError("Transfer amount must be positive.")

        self.account_service.withdraw(from_account_id, amount)
        try:
            self.account_service.deposit(to_account_id, amount)
        except Exception:
            self.account_service.deposit(from_account_id, amount)
            raise

        return self.tx_repo.record_transaction(from_account_id, to_account_id, amount)