import bcrypt
from database import cursor, conn


def register_user(name,email,password):

    hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt())

    cursor.execute(
        "INSERT INTO users (name,email,password,role) VALUES (?,?,?,?)",
        (name,email,hashed,"user")
    )

    conn.commit()


def login_user(email,password):

    cursor.execute(
        "SELECT password FROM users WHERE email=?",
        (email,)
    )

    data = cursor.fetchone()

    if data:

        stored = data[0]

        if bcrypt.checkpw(password.encode(),stored):

            return True

    return False