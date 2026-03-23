import streamlit as st
import uuid
from database import cursor, conn
from qr_generator import generate_qr

st.title("Add Item")

name = st.text_input("Item Name")
description = st.text_area("Description")
location = st.text_input("Location")

photo = st.file_uploader("Upload Item Image", type=["png", "jpg", "jpeg"])

if photo is not None:
    st.image(photo, width=200)

if photo is not None and st.button("Save Item"):
    # Create item_id after button press
    item_id = str(uuid.uuid4())[:8]  # Unique 8-character ID

    # Save image to uploads folder
    path = f"uploads/{item_id}.png"
    with open(path, "wb") as f:
        f.write(photo.read())

    # Insert item details into database
    cursor.execute(
        """
        INSERT INTO items 
        (item_id, owner_email, name, description, photo, location, status)
        VALUES (?,?,?,?,?,?,?)
        """,
        (
            item_id,
            st.session_state.user,  # Ensure user is logged in
            name,
            description,
            path,
            location,
            "active"
        )
    )
    conn.commit()

    st.success("Item saved successfully!")

    # Generate QR code using the item_id
    qr_path = generate_qr(item_id)

    st.subheader("QR Code Generated")
    st.image(qr_path)

    # Allow user to download QR code
    with open(qr_path, "rb") as file:
        st.download_button(
            label="Download QR Code",
            data=file,
            file_name=f"{item_id}_qr.png",
            mime="image/png"
        )