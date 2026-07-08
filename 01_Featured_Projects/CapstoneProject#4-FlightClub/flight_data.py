class FlightData:
    #This class is responsible for structuring the flight data.
    def __init__(self, origin, destination, flight_offer, inbound_date, outbound_date):
        self.origin = origin
        self.destination = destination
        self.price = flight_offer
        self.inbound_date = inbound_date
        self.outbound_date = outbound_date