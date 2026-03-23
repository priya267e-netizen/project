import streamlit as st
from streamlit_qrcode_scanner import qrcode_scanner

st.title("Scan QR Code")

qr = qrcode_scanner("Scan Item QR Code")

if qr:

    st.success("QR detected")

    item_id = qr.split("=")[-1]

    st.write("Item ID:", item_id)

    st.session_state.item_id = item_id

    st.switch_page("pages/item_public.py")