import streamlit as st

import database.repo as repo
from services.accounts import AccountService


def get_service() -> AccountService:
    if "account_service" not in st.session_state:
        st.session_state.account_service = AccountService(repo)
    return st.session_state.account_service


def render_result(ok: bool, message: str) -> None:
    if ok:
        st.success(message)
    else:
        st.error(message)


def main() -> None:
    st.set_page_config(page_title="My Bank MVP", layout="centered")
    st.title("My Bank")

    service = get_service()

    action = st.radio(
        "Action",
        ["Create Account", "Deposit", "Withdraw", "Transfer", "Balance & History"],
        horizontal=True,
    )

    if action == "Create Account":
        with st.form("create_account_form"):
            Account_name = st.text_input("Account name")
            initial_deposit = st.number_input("Initial deposit")
            submitted = st.form_submit_button("Create")
        if submitted:
            try:
                account = service.create_account(Account_name.strip(), initial_deposit)
                render_result(True, f"Account created: {account}")
            except Exception as exc:
                render_result(False, str(exc))

    elif action == "Deposit":
        with st.form("deposit_form"):
            account_namesid = service.get_all_accounts()
            names,ids=[],[]
            for x in account_namesid:
                names.append(x["name"])
                ids.append(x["id"])

            account = st.selectbox("Select account:", names )
            id = names.index("account")
            amount = st.number_input("Amount")
            submitted = st.form_submit_button("Deposit")
        if submitted:
            try:
                service.deposit(account_id,amount)
                render_result(True, f"{amount} completed to {account}")
            except Exception as exc:
                render_result(False, str(exc))

    elif action == "Withdraw":
        with st.form("withdraw_form"):
            account_id = st.text_input("Account ID")
            amount = st.number_input("Amount", min_value=0.0, step=10.0)
            submitted = st.form_submit_button("Withdraw")
        if submitted:
            try:
                service.withdraw(account_id=account_id.strip(), amount=amount)
                render_result(True, "Withdrawal completed.")
            except Exception as exc:
                render_result(False, str(exc))

    elif action == "Transfer":
        with st.form("transfer_form"):
            from_id = st.text_input("From Account ID")
            to_id = st.text_input("To Account ID")
            amount = st.number_input("Amount", min_value=0.0, step=10.0)
            submitted = st.form_submit_button("Transfer")
        if submitted:
            try:
                service.transfer(from_account_id=from_id.strip(), to_account_id=to_id.strip(), amount=amount)
                render_result(True, "Transfer completed.")
            except Exception as exc:
                render_result(False, str(exc))

    elif action == "Balance & History":
        account_id = st.text_input("Account ID")
        if st.button("Load"):
            try:
                balance = service.get_balance(account_id=account_id.strip())
                st.metric("Balance", balance)
                history = service.get_transactions(account_id=account_id.strip())
                st.dataframe(history, use_container_width=True)
            except Exception as exc:
                render_result(False, str(exc))


if __name__ == "__main__":
    main()