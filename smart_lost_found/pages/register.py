import streamlit as st
from auth import register_user

st.title("Register")

name = st.text_input("Name")

email = st.text_input("Email")

password = st.text_input("Password", type="password")

if st.button("Register"):

    register_user(name,email,password)

    st.success("Account created")

    st.switch_page("app.py")