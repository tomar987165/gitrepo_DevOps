#sending with attachment
import os
import smtplib
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email.mime.multipart import MIMEMultipart
from email import encoders


def send_email(subject,body):
    sender_email="tomar987165@gmail.com"
    receiver_email="sonam_Skills@pw.live"
    password="zoyn qxst erfo ydgk"

    #export varriable from linux: export EMAIL_PASSWORD="Your_Password"
    msg=MIMEMultipart()
    msg['subject']=subject
    msg["from"]=sender_email
    msg["to"]=receiver_email

    #Add message

    msg.attach(MIMEText("<h1>"+body+"<h1>", 'html')) #adding a text message
    filename="app.log"

    with open(filename,"rb") as attachment:
        mime_base=MIMEBase("application","octate-stream")
        mime_base.set_payload(attachment.read())

    # Encode file in ASCII for email.
    encoders.encode_base64(mime_base)
    mime_base.add_header('content-disposition', f'attachment', filename='Bank-Statement.log')
    msg.attach(mime_base)


    with smtplib.SMTP("smtp.gmail.com","587") as server:
        server.starttls() #encrypt connection
        server.login(sender_email,password)
        server.send_message(msg)
        print("Message send successfully")

send_email("Alert Message","Bank statement for the month of Novamber 2025")