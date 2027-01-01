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
        [ "balance" ,"Create Account", "Deposit", "Withdraw", "Transfer", "Balance & History"],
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
            account_namesid = service.get_accounts_data()
            names,ids , balance =[],[],[]
            for x in account_namesid:
                names.append(x["name"])
                ids.append(x["id"])
                balance.append(x["balance"])

            account = st.selectbox("Select account:", names )
            selected_index = names.index(account)
            account_id = ids[selected_index]
            account_balance = balance[selected_index]
            amount = st.number_input("Amount")
            submitted = st.form_submit_button("Deposit")
        if submitted:
            try:
                service.deposit(account_id,account_balance,amount)
                render_result(True, f"{amount} completed to {account}")
            except Exception as exc:
                render_result(False, str(exc))

    elif action == "Withdraw":
        with st.form("Withdraw_form"):
            account_namesid = service.get_accounts_data()
            names,ids,balance =[],[],[]
            for x in account_namesid:
                names.append(x["name"])
                ids.append(x["id"])
                balance.append(x["balance"])

            account = st.selectbox("Select account:", names )
            selected_index = names.index(account)
            account_id = ids[selected_index]
            account_balance = balance[selected_index]
            amount = st.number_input("Amount")
            submitted = st.form_submit_button("Withdraw")
        if submitted:
            try:
                service.withdraw(account_id,account_balance,amount)
                render_result(True, f"{amount} Withdraw from {account}")
            except Exception as exc:
                render_result(False, str(exc))

    elif action == "Transfer":
        with st.form("transfer_form"):
            account_namesid = service.get_accounts_data()
            names,ids,balance =[],[],[]
            for x in account_namesid:
                names.append(x["name"])
                ids.append(x["id"])
                balance.append(x["balance"])

            from_account = st.selectbox("From:", names )
            to_account = st.selectbox("To :", names )

            from_selected_index = names.index(from_account)
            to_selected_index = names.index(to_account)

            from_account_id = ids[from_selected_index]
            to_account_id = ids[to_selected_index]

            from_account_balance = balance[from_selected_index]
            to_account_balance = balance[to_selected_index]

            account_balance = balance[selected_index]
            amount = st.number_input("Amount")
            submitted = st.form_submit_button("Transfer")
        if submitted:
            try:
                service.transfer(from_account_id , to_account_id , from_account_balance , to_account_balance , amount )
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

    elif action == "balance":
        tatal=0
        for x in service.get_accounts_data():
            tatal = tatal + x['balance']
        card_html = f"""
                    <div style="
                        border: 1px solid #4583F5;
                        border-radius: 10px;
                        padding: 16px 20px;
                        margin-bottom: 12px;
                        background-color: #f9f9fb;
                        box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05);
                        display: flex;
                        justify-content: space-between;
                        align-items: center;
                    ">
                        <div>
                            <div style="font-size: 13px; color: #666; text-transform: uppercase; letter-spacing: 0.5px;">
                                Overrall Total
                            </div>
                            <div style="font-size: 20px; font-weight: 700; color: #1f2937;">
                                Total
                            </div>
                        </div>
                        <div style="text-align: right;">
                            <div style="font-size: 13px; color: #666;">
                                Balance
                            </div>
                            <div style="font-size: 22px; font-weight: 700; color: #16a34a;">
                                ${tatal}
                            </div>
                        </div>
                    </div>
                    """
        st.markdown(card_html, unsafe_allow_html=True)

        st.divider()
        
        for x in service.get_accounts_data():
            card_html = f"""
            <div style="
                border: 1px solid #e0e0e0;
                border-radius: 10px;
                padding: 16px 20px;
                margin-bottom: 12px;
                background-color: #f9f9fb;
                box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05);
                display: flex;
                justify-content: space-between;
                align-items: center;
            ">
                <div>
                    <div style="font-size: 13px; color: #666; text-transform: uppercase; letter-spacing: 0.5px;">
                        Account Name
                    </div>
                    <div style="font-size: 20px; font-weight: 700; color: #1f2937;">
                        {x['name']}
                    </div>
                </div>
                <div style="text-align: right;">
                    <div style="font-size: 13px; color: #666;">
                        Balance
                    </div>
                    <div style="font-size: 22px; font-weight: 700; color: #16a34a;">
                        ${x['balance']:,.2f}
                    </div>
                </div>
            </div>
            """
            st.markdown(card_html, unsafe_allow_html=True)

if __name__ == "__main__":
    main()