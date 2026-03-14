import streamlit as st
import streamlit as st
from bank import Bank

bank = Bank()

st.title("🏦 Bank Management System")

menu = [
"Create Account",
"Deposit Money",
"Withdraw Money",
"Show Details"
]

choice = st.sidebar.selectbox("Select Option", menu)

# CREATE ACCOUNT
if choice == "Create Account":

    st.subheader("Create Account")

    name = st.text_input("Name")
    age = st.number_input("Age", min_value=1)
    email = st.text_input("Email")
    pin = st.number_input("PIN", min_value=1000, max_value=9999)

    if st.button("Create Account"):
        result = bank.Createaccount(name, age, email, pin)
        st.success(result)

# DEPOSIT
elif choice == "Deposit Money":

    st.subheader("Deposit Money")

    acc = st.text_input("Account Number")
    pin = st.number_input("PIN")
    amount = st.number_input("Amount")

    if st.button("Deposit"):
        result = bank.depositmoney(acc, pin, amount)
        st.success(result)

# WITHDRAW
elif choice == "Withdraw Money":

    st.subheader("Withdraw Money")

    acc = st.text_input("Account Number")
    pin = st.number_input("PIN")
    amount = st.number_input("Amount")

    if st.button("Withdraw"):
        result = bank.withdrawmoney(acc, pin, amount)
        st.success(result)

# SHOW DETAILS
elif choice == "Show Details":

    st.subheader("Account Details")

    acc = st.text_input("Account Number")
    pin = st.number_input("PIN")

    if st.button("Show Details"):

        userdata=[i for i in Bank.data if i['accountno']==acc and i['pin']==pin]

        if not userdata:
            st.error("Account not found")

        else:
            st.write(userdata[0])
