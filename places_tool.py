import json


def get_top_places(city):

    with open("data/places.json", "r") as file:
        places = json.load(file)

    city_places = []

    for place in places:

        if place["city"].lower() == city.lower():
            city_places.append(place)

    city_places.sort(
        key=lambda x: x["rating"],
        reverse=True
    )

    return city_places[:3]


if __name__ == "__main__":

    places = get_top_places("Goa")

    print("\nTop Places To Visit\n")

    for place in places:

        print("--------------------")
        print("Name:", place["name"])
        print("Type:", place["type"])
        print("Rating:", place["rating"])