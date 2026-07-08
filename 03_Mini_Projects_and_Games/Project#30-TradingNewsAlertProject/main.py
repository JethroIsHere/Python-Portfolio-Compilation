import os
from dotenv import load_dotenv
import math
import requests
import datetime as dt
from twilio.rest import Client

load_dotenv()

STOCK = "TSLA"
COMPANY_NAME = "Tesla Inc"
NEWS_API_KEY = os.environ.get("NEWS_API_KEY")
TRADING_API_KEY = os.environ.get("TRADING_API_KEY")
account_sid = os.environ.get("TWILIO_ACCOUNT_SID")
auth_token = os.environ.get("TWILIO_AUTH_TOKEN")

STOCK_PARAMETERS ={
    "function": "TIME_SERIES_DAILY",
    "symbol": "IBM",
    "apikey":  TRADING_API_KEY
}

NEWS_PARAMETERS ={
    "q": "tesla",
    "from": "2025-1-17",
    "sortBy" : "publishedAt",
    "apiKey":  NEWS_API_KEY
}

# date = dt.datetime.now()
# current_date = str(date).split(" ")[0]

# stock = 'https://www.alphavantage.co/query='
# r = requests.get(stock, params=STOCK_PARAMETERS)
# r.raise_for_status()
# data = r.json()

# previous_day = float(data["Time Series (Daily)"]["2025-01-17"]["4. close"])
# day_before_yesterday = float(data["Time Series (Daily)"]["2025-01-16"]["4. close"])
# percentage = previous_day - day_before_yesterday
# result = percentage / previous_day
# estimated_percentage = (round(result, 4))*100

previous_day = 224.79
day_before_yesterday = 222.66
percentage = previous_day - day_before_yesterday
result = percentage / previous_day
estimated_percentage = (round(result, 4))*100


news_list =[]
if previous_day > day_before_yesterday or previous_day < day_before_yesterday:
    news_request = requests.get(url="https://newsapi.org/v2/everything", params=NEWS_PARAMETERS)
    news_request.raise_for_status()
    news_data = news_request.json()
    percent = f"{NEWS_PARAMETERS["q"].title()}: 🔺{estimated_percentage}%"

    def body(n):
        headline = f"Headline: {news_data['articles'][n]['title']}"
        brief = f"Brief: {news_data['articles'][n]['description']}\n"

        return f"{headline}\n{brief}"

    for n in range(0,3):
        if previous_day > day_before_yesterday:
            client = Client(account_sid, auth_token)
            message = client.messages.create(
                body=f"{percent}\n{body(n)}",
                from_="+15074484569",
                to="+639106164384"
            )
            print(message.status)
        else:
            client = Client(account_sid, auth_token)
            message = client.messages.create(
                body=f"{percent}\n{body(n)}",
                from_="+15074484569",
                to="+639106164384"
            )
            print(message.status)

## STEP 1: Use https://www.alphavantage.co
# When STOCK price increase/decreases by 5% between yesterday and the day before yesterday then print("Get News").

## STEP 2: Use https://newsapi.org
# Instead of printing ("Get News"), actually get the first 3 news pieces for the COMPANY_NAME. 

## STEP 3: Use https://www.twilio.com
# Send a seperate message with the percentage change and each article's title and description to your phone number. 


#Optional: Format the SMS message like this: 
"""
TSLA: 🔺2%
Headline: Were Hedge Funds Right About Piling Into Tesla Inc. (TSLA)?. 
Brief: We at Insider Monkey have gone over 821 13F filings that hedge funds and prominent investors are required to file by the SEC The 13F filings show the funds' and investors' portfolio positions as of March 31st, near the height of the coronavirus market crash.
or
"TSLA: 🔻5%
Headline: Were Hedge Funds Right About Piling Into Tesla Inc. (TSLA)?. 
Brief: We at Insider Monkey have gone over 821 13F filings that hedge funds and prominent investors are required to file by the SEC The 13F filings show the funds' and investors' portfolio positions as of March 31st, near the height of the coronavirus market crash.
"""

