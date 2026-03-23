import qrcode
import os

def generate_qr(item_id):

    # create folder if not exists
    if not os.path.exists("qrcodes"):
        os.makedirs("qrcodes")

    url = f"http://localhost:8501/?item_id={item_id}"

    img = qrcode.make(url)

    path = f"qrcodes/{item_id}.png"

    img.save(path)

    return path