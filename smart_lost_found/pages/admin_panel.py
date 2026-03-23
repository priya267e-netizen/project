import streamlit as st
from database import cursor

st.title("Admin Panel")

# total users
cursor.execute("SELECT COUNT(*) FROM users")
users = cursor.fetchone()[0]

# total items
cursor.execute("SELECT COUNT(*) FROM items")
items = cursor.fetchone()[0]

st.metric("Total Users", users)
st.metric("Total Items", items)