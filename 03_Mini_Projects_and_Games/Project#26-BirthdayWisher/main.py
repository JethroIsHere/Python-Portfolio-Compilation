##################### Extra Hard Starting Project ######################

# 1. Update the birthdays.csv

# 2. Check if today matches a birthday in the birthdays.csv

# 3. If step 2 is true, pick a random letter from letter templates and replace the [NAME] with the person's actual name from birthdays.csv

# 4. Send the letter generated in step 3 to that person's email address.

import os
from dotenv import load_dotenv
import smtplib
import random
import datetime as dt
import pandas as pd
#
load_dotenv()
df = pd.read_csv('birthdays.csv')

for index, row in df.iterrows():
    name = row['name']
    email = row['email']
    month = row['month']
    day = row['day']

    birthday_greeting_sender = dt.datetime.now()
    if birthday_greeting_sender.day == day and birthday_greeting_sender.month == month:
        my_email = os.environ.get("MY_EMAIL")
        password = os.environ.get("EMAIL_PASSWORD")
        random_number = random.randint(1, 3)
        with smtplib.SMTP("smtp.gmail.com",port=587) as connection:
            connection.starttls()
            connection.login(user=my_email, password=password)
            with open(f"./letter_templates/letter_{random_number}.txt") as file:
                cont = file.read()
                with open(f"./letter_templates/letter_{random_number}.txt") as new_file:
                    replaced = cont.replace("[NAME]", str(name))
                    print(replaced)
            connection.sendmail(
                    from_addr=my_email,
                    to_addrs=email,
                    msg=f"Subject: Happy Birthday {name}!\n\n{replaced}")

