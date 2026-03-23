import streamlit as st
from database import create_tables

# create database tables
create_tables()

# session initialize
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user" not in st.session_state:
    st.session_state.user = None

if "item_id" not in st.session_state:
    st.session_state.item_id = None


# -------- QR LINK CHECK --------
query = st.query_params

if "item_id" in query:

    st.session_state.item_id = query["item_id"]

    st.switch_page("pages/item_public.py")


# -------- LOGIN PAGE --------
st.set_page_config(
    page_title="Smart Asset Recovery",
    page_icon="🔎",
    layout="wide"
)

st.title("🔎 Smart Asset Recovery System")

st.markdown("### Recover Lost Items Using QR Technology")

col1,col2 = st.columns(2)

with col1:
    st.image("https://cdn-icons-png.flaticon.com/512/2921/2921222.png", width=250)

with col2:

    st.subheader("Login")

    email = st.text_input("Email")

    password = st.text_input("Password", type="password")

    if st.button("Login"):

        from auth import login_user

        user = login_user(email,password)

        if user:

            st.session_state.logged_in = True
            st.session_state.user = email

            st.success("Login Successful")

            st.switch_page("pages/dashboard.py")

        else:

            st.error("Invalid Email or Password")


st.markdown("---")

st.write("New User?")

if st.button("Register Here"):

    st.switch_page("pages/register.py")