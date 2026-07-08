from time import strftime

from dotenv import load_dotenv
import os, requests
from datetime import datetime, timedelta
TIMEFRAME = str(datetime.now() + timedelta(days=182)).split(" ")[0]
load_dotenv()

class FlightSearch:
    #This class is responsible for talking to the Flight Search API.
    def __init__(self, city_name):
        self.city = city_name.upper()
        self.api_key = os.getenv("AMADEUS_API_KEY")
        self.api_secret = os.getenv("AMADEUS_API_PASSWORD")
        self.api_flight_deal = os.getenv("AMADEUS_FLIGHT_OFFER_ENDPOINT")
        self.iata_code = self.get_iata_codes(self.city)

    def get_access_token(self):
        header = {
            'Content-Type': 'application/x-www-form-urlencoded'
        }
        body = {
            'grant_type': 'client_credentials',
            'client_id': self.api_key,
            'client_secret': self.api_secret
        }
        response = requests.post(url=os.getenv("AMADEUS_TOKEN_ENDPOINT"), headers=header, data=body)
        response.raise_for_status()
        if response.status_code == 200:
            json_response = response.json()
            return json_response["access_token"]

    def get_iata_codes(self, city):
        header = {
            "Authorization": f"Bearer {self.get_access_token()}"
        }
        params = {
            "keyword": city
        }
        response = requests.get(url=os.getenv("AMADEUS_CITY_ENDPOINT"), headers=header, params=params)
        response.raise_for_status()
        if response.status_code == 200:
            json_response = response.json()
            locations = json_response.get("data", [])
            if locations:
                return locations[0].get("iataCode", "None")

    def get_flight_offer(self,iata_code_origin, iata_code_destination):
        header = {
            "Authorization": f"Bearer {self.get_access_token()}"
        }
        params = {
            "originLocationCode": iata_code_origin,
            "destinationLocationCode": iata_code_destination,
            "departureDate": TIMEFRAME,
            "adults": 1,
            "currencyCode": "PHP"
        }

        try:
            params["nonStop"] = "true"
            response = requests.get(url=os.getenv("AMADEUS_FLIGHT_OFFER_ENDPOINT"), headers=header, params=params)
            response.raise_for_status()
            response_json = response.json()

            if not response_json or 'data' not in response_json or not response_json['data']:
                raise ValueError
            message = "This is a direct flight"
            sorted_offers = sorted(response_json['data'], key=lambda x: float(x['price']['grandTotal']))

        except ValueError as e:
            print(e)

            params["nonStop"] = "false"
            response = requests.get(url=os.getenv("AMADEUS_FLIGHT_OFFER_ENDPOINT"), headers=header, params=params)
            response.raise_for_status()
            response_json = response.json()
            message = "This is an indirect flight."
            sorted_offers = sorted(response_json['data'], key=lambda x: float(x['price']['grandTotal']))

        except Exception as e:
            print("An unexpected error occurred:", e)
            return None, None, None

        if sorted_offers is not None and len(sorted_offers) > 0:
            cheapest_offer = sorted_offers[0]
            cheapest_price = cheapest_offer['price']['grandTotal']
            inbound_date = cheapest_offer['itineraries'][0]['segments'][0]['arrival']['at']
            outbound_date = cheapest_offer['itineraries'][0]['segments'][0]['departure']['at']
            return cheapest_price, inbound_date, outbound_date, message
        else:
            cheapest_offer = None
            return cheapest_offer, None, None, None

