import json
import os
import requests
import datetime as dt


APP_ID = os.environ.get("APP_ID")
API_KEY = os.environ.get("API_KEY")
NATURAL_LANGUAGE_ENDPOINT = os.environ.get("NATURAL_LANGUAGE_ENDPOINT")
SHEETY_GET_ENPOINT = os.environ.get("SHEETY_GET_ENPOINT")
SHEETY_TOKEN = os.environ.get("SHEETY_TOKEN")

HEADER = {
    "x-app-id": APP_ID,
    "x-app-key": API_KEY
}

SHEETY_HEADER = {
    "Content-Type": "application/json",
    "Authorization": SHEETY_TOKEN
}

PARAMETERS = {
    "query": str(input("Tell me which exercises you did:\n"))
}

response = requests.post(url=NATURAL_LANGUAGE_ENDPOINT, json=PARAMETERS, headers=HEADER)
response.raise_for_status()
exercise = response.json()

date = dt.datetime.now()
DATE = date.strftime("%Y/%m/%d")
TIME = date.strftime("%H:%M:%S")
EXERCISE = exercise["exercises"][0]["name"].title()
DURATION = int(round(exercise["exercises"][0]["duration_min"]))
CALORIES = round(exercise["exercises"][0]["nf_calories"])

body = {
    "workout": {
        "date": DATE,
        "time": TIME,
        "exercise": EXERCISE,
        "duration": DURATION,
        "calories": CALORIES
    }
}


sheety = requests.post(url=SHEETY_GET_ENPOINT, data=json.dumps(body), headers=SHEETY_HEADER)
sheety.raise_for_status()
print(sheety.json())