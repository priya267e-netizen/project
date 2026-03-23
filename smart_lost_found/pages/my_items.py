import streamlit as st
import pandas as pd
from database import conn

st.header("My Items")

query = "SELECT * FROM items WHERE owner_email=?"

df = pd.read_sql(query,conn,params=(st.session_state.user,))

st.dataframe(df)