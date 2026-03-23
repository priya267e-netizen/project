import streamlit as st

st.title("Dashboard")

if st.button("Add Item"):
    st.switch_page("pages/add_item.py")

if st.button("Logout"):

    st.session_state.logged_in = False
    st.session_state.page = "login"

    st.rerun()