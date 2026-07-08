import requests, json, os
from dotenv import load_dotenv

load_dotenv()

SHEETY_TOKEN = os.getenv("SHEETY_TOKEN")
SHEETY_API = os.getenv("SHEETY_API")
SHEETY_API_USERS = os.getenv("SHEETY_API_USERS")
SHEETY_HEADER = {
    "Content-Type": "application/json",
    "Authorization": SHEETY_TOKEN
}

class DataManager:
    #This class is responsible for talking to the Google Sheet.
    def __init__(self):
        self.response = requests.get(url=SHEETY_API, headers=SHEETY_HEADER)
        self.response.raise_for_status()
        self.data_dict = self.response.json()


def put_data(data_sheet, m):
    put_response = requests.put(url=f"{SHEETY_API}/{m}", data=json.dumps(data_sheet), headers=SHEETY_HEADER)
    put_response.raise_for_status()
    if put_response.status_code == 200:
        json_response = put_response.json()
        return json_response

def get_users():
    response = requests.get(url=SHEETY_API_USERS, headers=SHEETY_HEADER)
    response.raise_for_status()
    return response.json()

