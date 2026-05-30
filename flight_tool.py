import json


def search_cheapest_flight(source, destination):

    with open("data/flights.json", "r") as file:
        flights = json.load(file)

    matching_flights = []

    for flight in flights:

        if (
            flight["from"].lower() == source.lower()
            and flight["to"].lower() == destination.lower()
        ):
            matching_flights.append(flight)

    if not matching_flights:
        return None

    cheapest_flight = min(
        matching_flights,
        key=lambda x: x["price"]
    )

    return cheapest_flight


if __name__ == "__main__":

    flight = search_cheapest_flight(
        "Hyderabad",
        "Goa"
    )

    print("\nBest Flight Found\n")

    print("Airline:", flight["airline"])
    print("Price:", flight["price"])
    print("Departure:", flight["departure_time"])
    print("Arrival:", flight["arrival_time"])