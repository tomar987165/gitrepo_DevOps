import smtplib
from email.mime.text import MIMEText

def send_email(subject,body):
    sender_email="tomar987165@gmail.com"
    receiver_email="sonam_Skills@pw.live"
    password="zoyn qxst erfo ydgk"

    msg=MIMEText(body)
    msg['subject']=subject
    msg["from"]=sender_email
    msg["to"]=receiver_email

    with smtplib.SMTP("smtp.gmail.com","587") as server:
        server.starttls() #encrypt connection
        server.login(sender_email,password)
        server.send_message(msg)
        print("Message send successfully")

send_email("Test email","Check function email")