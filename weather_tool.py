import requests


def get_weather():

    latitude = 15.2993
    longitude = 74.1240

    url = (
        f"https://api.open-meteo.com/v1/forecast"
        f"?latitude={latitude}"
        f"&longitude={longitude}"
        f"&daily=temperature_2m_max"
        f"&timezone=auto"
    )

    response = requests.get(url)

    data = response.json()

    return data["daily"]


if __name__ == "__main__":

    weather = get_weather()

    print(weather)