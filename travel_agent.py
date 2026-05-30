print("Program Started")

import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..")
    )
)

from tools.flight_tool import search_cheapest_flight
from tools.hotel_tool import recommend_hotel
from tools.places_tool import get_top_places
from tools.budget_tool import estimate_budget
from tools.weather_tool import get_weather


def create_trip_plan():

    source = input("Enter Source City: ")
    destination = input("Enter Destination City: ")
    nights = int(input("Enter Number of Days: "))

    flight = search_cheapest_flight(
        source,
        destination
    )

    if flight is None:
        print("\nNo flights found for this route.")
        return

    hotel = recommend_hotel(destination)

    if hotel is None:
        print("\nNo hotels found.")
        return

    places = get_top_places(destination)

    weather = get_weather()

    budget = estimate_budget(
        flight_cost=flight["price"],
        hotel_cost_per_night=hotel["price_per_night"],
        nights=nights
    )

    print("\n")
    print("=" * 50)
    print("AI TRAVEL PLAN")
    print("=" * 50)

    print(f"\nTrip: {source} → {destination}")

    print("\nFlight Selected")
    print("----------------")
    print(f"{flight['airline']} | ₹{flight['price']}")

    print("\nHotel Selected")
    print("----------------")
    print(f"{hotel['name']} | {hotel['stars']} Stars")
    print(f"₹{hotel['price_per_night']} per night")

    print("\nPlaces To Visit")
    print("----------------")

    for place in places:
        print(f"{place['name']} ({place['rating']})")

    print("\nDay-wise Itinerary")
    print("----------------")

    for i in range(nights):

        if i < len(places):
            print(
                f"Day {i+1}: Visit {places[i]['name']}"
            )

        else:
            print(
                f"Day {i+1}: Free Exploration"
            )

    print("\nWeather Forecast")
    print("----------------")

    for day, temp in zip(
        weather["time"][:nights],
        weather["temperature_2m_max"][:nights]
    ):
        print(f"{day} : {temp}°C")

    print("\nBudget")
    print("----------------")
    print(f"Flight Cost: ₹{budget['flight_cost']}")
    print(f"Hotel Cost: ₹{budget['hotel_cost']}")
    print(f"Food Cost: ₹{budget['food_cost']}")
    print(f"Local Travel Cost: ₹{budget['local_travel_cost']}")
    print(f"Total Cost: ₹{budget['total_budget']}")


if __name__ == "__main__":
    create_trip_plan()