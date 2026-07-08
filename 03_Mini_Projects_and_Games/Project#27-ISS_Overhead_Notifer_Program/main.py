import os
from dotenv import load_dotenv
import requests
from datetime import datetime as dt
import smtplib

load_dotenv()

LATITUDE = float(11.020115)
LONGITUDE = float(122.633157)

parameters = {
    "lat": LATITUDE,
    "lng": LONGITUDE,
    "formatted": 0
}

response = requests.get("https://api.sunrise-sunset.org/json", params=parameters)
response.raise_for_status()
data = response.json()
sunrise = int(data["results"]["sunrise"].split("T")[1].split(":")[0])
sunset = int(data["results"]["sunset"].split("T")[1].split(":")[0])


time_ = dt.now()

my_email = os.environ.get("MY_EMAIL")
password = os.environ.get("EMAIL_PASSWORD")

import time

while True:
    res = requests.get("http://api.open-notify.org/iss-now.json")
    res.raise_for_status()
    data = res.json()
    longitude = float(data["iss_position"]["longitude"])
    latitude = float(data["iss_position"]["latitude"])
    iss_position = [longitude, latitude]
    print(iss_position)
    if (117 <= longitude <= 127 and 6 <= latitude <= 16) and (time_.hour >= sunset or time_.hour < sunrise):
        with smtplib.SMTP("smtp.gmail.com", port=587) as connection:
            connection.starttls()
            connection.login(user=my_email, password=password)
            connection.sendmail(
                from_addr=my_email,
                to_addrs="jetdanocup@gmail.com",
                msg="Subject: Hey, you might want to see this!\n\nLook up, the ICC is currently at your position!"
            )
            print("Email sent successfully!")
    time.sleep(60)

