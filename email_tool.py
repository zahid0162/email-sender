import smtplib
from email.mime.text import MIMEText

def send_email(sender_email, password, to, subject, body):

    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = sender_email
    msg["To"] = to

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(sender_email, password)
        server.send_message(msg)

    return "Email sent successfully"