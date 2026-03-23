import smtplib
from email.mime.text import MIMEText

def send_mail(owner_email,location):

    sender="yourmail@gmail.com"
    password="APP_PASSWORD"

    body=f"""
Your item has been found.

Location:
{location}
"""

    msg=MIMEText(body)

    msg["Subject"]="Item Found"
    msg["From"]=sender
    msg["To"]=owner_email

    server=smtplib.SMTP_SSL("smtp.gmail.com",465)

    server.login(sender,password)

    server.sendmail(sender,owner_email,msg.as_string())

    server.quit()