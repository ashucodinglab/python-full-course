# Mini app 3: weather app
import requests 

GEO_URL = "https://geocoding-api.open-meteo.com/v1/search?count=1&name="
WEATHER_URL = "https://api.open-meteo.com/v1/forecast?current=temperature_2m"


def find_city(name: str) -> dict:
    """Look up a city and return the best match.

    Args:
        name (str): The city, for example "Paris".

    Returns:
        dict: The city with its latitude and longitude, empty
              if nothing was found.
    """
    answer = requests.get(GEO_URL + name, timeout=5)
    answer.raise_for_status()
    results = answer.json().get("results", [])
    return results[0] if results else {}


def get_temperature(city: dict) -> float:
    """Ask for the current temperature of a city.

    Args:
        city (dict): A city from find_city, with latitude & longitude

    Returns:
        float: The temperature in degrees Celsius.
    """
    url = f"{WEATHER_URL}&latitude={city['latitude']}&longitude={city['longitude']}"
    answer = requests.get(url, timeout=5)
    answer.raise_for_status()
    return answer.json()["current"]["temperature_2m"]


name = input("City: ").strip()
try:
    city = find_city(name)
    if not city:
        print(f"Sorry, I can't find {name}")
    else:
        temperature = get_temperature(city)
        print(f"{city['name']}, {city['country']}: {temperature} °C")
except requests.RequestException:
    print("No connection right now, please try again later")
