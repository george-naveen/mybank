from services.transaction import TransactionTransferService
import streamlit as st
class AccountService:
    def __init__(self, repo ):
        self.repo = repo
        if "log_recode" not in st.session_state:
            st.session_state.log_recode = TransactionTransferService(repo)
        self.log_recode = st.session_state.log_recode

    def create_account(self, account_name, initial_balance=0.0):
        if not account_name:
            raise ValueError("Account name is required.")
        if initial_balance < 0:
            raise ValueError("Initial balance cannot be negative.")
        return self.repo.create_account(account_name, initial_balance)

    def get_accounts_data(self):
        account_list = self.repo.accounts_data()
        return account_list

    # def get_account(self, account_id):
    #     account = self.repo.get_account(account_id)
    #     if account is None:
    #         raise LookupError(f"Account {account_id} not found.")
    #     return account
    
    # def get_balance(self , account):
    #     return self.repo.get_balance(account)

    def deposit(self, account_id, balance , amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.log_recode.cash_in(account_id, amount)
        return self.repo.update_balance(account_id, balance + amount)

    def withdraw(self, account_id,balance, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if balance < amount:
            raise ValueError("Insufficient balance.")
        self.log_recode.cash_out(account_id, amount)
        return self.repo.update_balance(account_id, balance - amount)


    def inner_tranfers(self,from_account_id , to_account_id , from_account_balance , to_account_balance , amount):
        if from_account_balance < amount:
            raise ValueError("Insufficient balance.")
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        self.log_recode.make_transaction(from_account_id , to_account_id , amount)       
        self.repo.update_balance(from_account_id, from_account_balance - amount)
        return self.repo.update_balance(to_account_id, to_account_balance + amount)

    def recode_log(self):
        return self.log_recode.view_recodes()