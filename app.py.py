import streamlit as st
from bank import Bank

bank = Bank()

st.title("Bank Management System")

menu = ["Create Account","Deposit","Withdraw","Show Details","Delete Account"]
choice = st.sidebar.selectbox("Menu", menu)

if choice == "Create Account":
    st.subheader("Create Account")
    bank.Createaccount()

elif choice == "Deposit":
    st.subheader("Deposit Money")
    bank.depositmoney()

elif choice == "Withdraw":
    st.subheader("Withdraw Money")
    bank.withdrawmoney()

elif choice == "Show Details":
    st.subheader("Account Details")
    bank.showdetail()

elif choice == "Delete Account":
    st.subheader("Delete Account")
    bank.delete()
