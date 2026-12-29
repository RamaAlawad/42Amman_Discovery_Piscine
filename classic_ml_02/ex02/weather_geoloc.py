#!/usr/bin/env python3
import requests

GEO_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"


def get_json(url, params):
    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    return response.json()


def find_location(name):
    data = get_json(GEO_URL, {"name": name, "count": 1})
    results = data.get("results")
    if not results:
        return None
    return results[0]


def show_weather(place):
    params = {
        "latitude": place["latitude"],
        "longitude": place["longitude"],
        "current": "temperature_2m,relative_humidity_2m,cloud_cover,wind_speed_10m",
    }
    current = get_json(WEATHER_URL, params)["current"]
    country = place.get("country", "unknown country")
    print(f"The current weather in {place['name']} is:")
    print(f"- temperature(C): {current['temperature_2m']}")
    print(f"- humidity: {current['relative_humidity_2m']}%")
    print(f"- cloud: {current['cloud_cover']}%")
    print(f"- wind: {current['wind_speed_10m']}km/h")
    print(f"- country: {country}")


def main():
    try:
        name = input("Location?: ").strip()
        if not name:
            print("Error: please enter a location name.")
            return
        place = find_location(name)
        if place is None:
            print(f"Error: location '{name}' was not found.")
            return
        show_weather(place)
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye.")
    except UnicodeDecodeError:
        print("Error: invalid characters in input.")
    except (requests.RequestException, ValueError, KeyError, TypeError):
        print("Error: could not get the weather. Check your connection.")


if __name__ == "__main__":
    main()