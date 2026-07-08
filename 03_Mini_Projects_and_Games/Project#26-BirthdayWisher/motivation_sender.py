# import smtplib
#
# my_email = "jethroroland.danocup@gmail.com"
# password = "yijfernapqftygme"
# # connection = smtplib.SMTP("smtp.gmail.com",port=587)
# # connection.starttls()
# # connection.login(user=my_email, password=password)
# # connection.sendmail(from_addr=my_email, to_addrs="jet3danocup@gmail.com", msg="Subject: Greetings\n\nHello")
# # connection.close()
#
# with  smtplib.SMTP("smtp.gmail.com",port=587) as connection:
#     connection.starttls()
#     connection.login(user=my_email, password=password)
#     connection.sendmail(
#         from_addr=my_email,
#         to_addrs="jet3danocup@gmail.com",
#         msg="Subject: Greetings\n\nHello")

# now =dt.datetime.now()
# year = now.year
# month = now.month
# day_of_the_week = now.weekday()
# day = now.day
# hour = now.hour
#
# date_of_birth = dt.datetime(year=2004, month=3, day=18)
# print(date_of_birth)

import os
from dotenv import load_dotenv
import smtplib
import random
import datetime as dt

load_dotenv()

with open('quotes.txt', 'r') as file:
    lines = file.readlines()
lines = [line.strip() for line in lines]

tuesday_motivation_sender = dt.datetime.now()
if tuesday_motivation_sender.weekday() == 1:
    my_email = os.environ.get("MY_EMAIL")
    password = os.environ.get("EMAIL_PASSWORD")


    with smtplib.SMTP("smtp.gmail.com",port=587) as connection:
        connection.starttls()
        connection.login(user=my_email, password=password)
        connection.sendmail(
            from_addr=my_email,
            to_addrs="jet3danocup@gmail.com",
            msg=f"Subject: Greetings\n\n{random.choice(lines)}")