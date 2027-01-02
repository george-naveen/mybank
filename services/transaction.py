class TransactionTransferService:
    def __init__(self, repo ):
        self.repo = repo

    def make_transaction(self,from_account_id , to_account_id , amount):
        self.repo.add_transaction(from_account_id ,"cash_out", amount)
        return self.repo.add_transaction(to_account_id ,"cash_in", amount)


    def cash_in(self, account_id , amount):
        return self.repo.add_transaction(account_id ,"cash_in", amount)

    def cash_out(self, account_id , amount):
        return self.repo.add_transaction(account_id ,"cash_out", amount)


    def view_recodes(self):
        return self.repo.full_list_transactions()
        