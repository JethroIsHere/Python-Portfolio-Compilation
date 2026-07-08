import smtplib

from email.mime.text import MIMEText
from twilio.rest import Client
from dotenv import load_dotenv
import os
load_dotenv()

class NotificationManager:
    #This class is responsible for sending notifications with the deal flight details.
    def __init__(self, message_to_be_sent):
        self.account_sid = os.getenv("ACCOUNT_SID")
        self.account_token = os.getenv("ACCOUNT_TOKEN")
        self.twilio_number = os.getenv("TWILIO_NUMBER")
        self.phone_number = os.getenv("PHONE_NUMBER")
        self.email = os.getenv("EMAIL")
        self.password = os.getenv("MAIL_PASSWORD")
        self.message = message_to_be_sent

    def send_message(self):
        client = Client(self.account_sid, self.account_token)

        # Define the sender and recipient phone numbers
        from_phone_number = self.twilio_number
        to_phone_number = self.phone_number

        message = client.messages.create(
            body=self.message,
            from_=from_phone_number,
            to=to_phone_number
        )

        print(f"Message sent! SID: {message.sid}")

    def send_email(self, email):
        message = MIMEText(self.message, 'plain', 'utf-8')
        with smtplib.SMTP("smtp.gmail.com",port=587) as connection:
            connection.starttls()
            connection.login(user=self.email, password=self.password)
            connection.sendmail(
                    from_addr=self.email,
                    to_addrs=email,
                    msg=str(message))
