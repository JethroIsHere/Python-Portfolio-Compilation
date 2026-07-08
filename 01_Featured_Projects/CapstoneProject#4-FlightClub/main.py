#This file will need to use the DataManager,FlightSearch, FlightData, NotificationManager classes to achieve the program requirements.
# import requests

from data_manager import *
from pprint import pprint
from flight_search import FlightSearch
from flight_data import FlightData
from notification_manager import NotificationManager
import json

DEFAULT_ORIGIN = "ILO"

data = DataManager()
sheet_data = data.data_dict["prices"]
users = get_users()["users"]

cities = [FlightSearch(sheet_data[n]["city"]) for n in range(0, len(sheet_data))]

for m in range(0, len(sheet_data)):
    city_name = sheet_data[m]["city"]
    flight_search = FlightSearch(city_name)
    sheet_data[m]["iataCode"] = flight_search.iata_code
    iata_code = {
        "price": {
            "iataCode": sheet_data[m]["iataCode"]
        }
    }
    lowestPrice = sheet_data[m]["lowestPrice"]
    # put_data(iata_code, m + 2)

    city_iata_code = sheet_data[m]["iataCode"]

    flight_offer, inbound_date, outbound_date, message = flight_search.get_flight_offer(DEFAULT_ORIGIN, sheet_data[m]["iataCode"])

    flight_data = FlightData(DEFAULT_ORIGIN, city_iata_code, flight_offer, inbound_date, outbound_date)

    if flight_data.price is None or float(flight_data.price) > float(lowestPrice):
        print(f"There are no flights available currently from {flight_data.origin} to {city_name} or the cost is higher than usual.")
    else:
        message = f"LOW PRICE ALERT!!! The price to {city_name} is only ₱{flight_data.price}. {message}\nTo expand the details: {flight_data.origin}(Iloilo) to {flight_data.destination} leaves from {inbound_date} and expects to arrive by {outbound_date}."
        messenger = NotificationManager(message)
        for n in range(0, len(users)):
            email = users[n]["email"]
            messenger.send_email(email)
        # messenger.send_message()
    # pprint(sheet_data)


