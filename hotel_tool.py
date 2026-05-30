import json


def recommend_hotel(city):

    with open("data/hotels.json", "r") as file:
        hotels = json.load(file)

    city_hotels = []

    for hotel in hotels:

        if hotel["city"].lower() == city.lower():
            city_hotels.append(hotel)

    if not city_hotels:
        return None

    best_hotel = max(
        city_hotels,
        key=lambda x: (x["stars"], -x["price_per_night"])
    )

    return best_hotel


if __name__ == "__main__":

    hotel = recommend_hotel("Goa")

    print("\nRecommended Hotel\n")

    print("Name:", hotel["name"])
    print("Stars:", hotel["stars"])
    print("Price Per Night:", hotel["price_per_night"])
    print("Amenities:", ", ".join(hotel["amenities"]))