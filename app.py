import streamlit as st

account_name = st.text_input("Account Name :")
account_name_btn = st.bottom("ADD")

if account_name_btn:
    print(account_name)