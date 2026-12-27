from datetime import datetime

class Transaction:
    def __init__(self, id, account_id, tx_type, details ,  amount, created_at):
        self.id = id
        self.account_id = account_id
        self.tx_type = tx_type  # "cash_in", "cash_out", "transfer"
        self.details = details
        self.amount = amount
        self.created_at = created_at
        self.created_at =  datetime
