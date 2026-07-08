from bs4 import BeautifulSoup
import requests
import smtplib
import os
from dotenv import load_dotenv

load_dotenv(dotenv_path="secret.env")

headers = {
    "Cache-Control": "max-age=0",
    "sec-ch-ua": '"Google Chrome";v="137", "Chromium";v="137", "Not/A)Brand";v="24"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": '"Windows"',
    "upgrade-insecure-requests": "1",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
    "sec-fetch-site": "cross-site",
    "sec-fetch-mode": "navigate",
    "sec-fetch-user": "?1",
    "sec-fetch-dest": "document",
    "Accept-Encoding": "gzip, deflate, br, zstd",
    "Accept-Language": "en-US,en;q=0.9,ja-JP;q=0.8,ja;q=0.7",
    "priority": "u=0, i",
    "x-forwarded-proto": "https",
    "x-https": "on",
    "X-Forwarded-For": "111.90.217.101"
}

EMAIL = os.environ.get("YOUR_EMAIL")
EMAIL_PASSWORD = os.environ.get("YOUR_PASSWORD")
TARGET_PRICE = float(os.environ.get("TARGET_PRICE"))
SMTP_SERVER = os.environ.get("SMTP_SERVER")
SMTP_PORT = int(os.environ.get("SMTP_PORT"))
PRODUCT_URL = os.environ.get("PRODUCT_URL")

response = requests.get(PRODUCT_URL, headers=headers)
soup = BeautifulSoup(response.text, 'html.parser')

# olpWrapper, aok-offscreen, twisterAvailability
whole = soup.select_one(selector=".a-price-whole")
fraction = soup.select_one(selector=".a-price-fraction")

title = soup.select_one("#productTitle").getText().strip()

price_whole = soup.select_one(".a-price-whole").getText().strip()
price_fraction = soup.select_one(".a-price-fraction").getText().strip()

if price_whole and price_fraction:
    price_str = price_whole + price_fraction
    current_price = float(price_str)
    print(f"Product: {title}")
    print(f"Current Price: ${current_price}")

    if current_price < TARGET_PRICE:
        subject = f"Price Alert: {title} is now ${current_price}"
        body = f"{title} is now ${current_price}!\nBuy here: {PRODUCT_URL}"

        message = f"Subject: {subject}\n\n{body}"

        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as connection:
            connection.starttls()
            connection.login(user=EMAIL, password=EMAIL_PASSWORD)
            connection.sendmail(from_addr=EMAIL, to_addrs=EMAIL, msg=message.encode("utf-8"))

        print("📩 Email sent!")
    else:
        print("No email sent. Price is still too high.")
else:
    print("⚠️ Price not found on the page.")