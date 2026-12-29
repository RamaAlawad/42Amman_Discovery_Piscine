#!/usr/bin/env python3
import requests

URL = "https://api.open-meteo.com/v1/forecast"


def ask_number(name, low, high):
    text = input(f"{name}?: ")
    try:
        value = float(text)
    except ValueError:
        print("Error: please enter a number.")
        return None
    if not low <= value <= high:
        print(f"Error: {name} must be between {low} and {high}.")
        return None
    return value


def show_weather(lat, lon):
    params = {
        "latitude": lat,
        "longitude": lon,
        "current": "temperature_2m,relative_humidity_2m,cloud_cover,wind_speed_10m",
    }
    try:
        response = requests.get(URL, params=params, timeout=10)
        response.raise_for_status()
        current = response.json()["current"]
        print("The current weather for this location is:")
        print(f"- temperature(C): {current['temperature_2m']}")
        print(f"- humidity: {current['relative_humidity_2m']}%")
        print(f"- cloud: {current['cloud_cover']}%")
        print(f"- wind: {current['wind_speed_10m']}km/h")
    except (requests.RequestException, ValueError, KeyError, TypeError):
        print("Error: could not get the weather.")


def main():
    try:
        lat = ask_number("Latitude", -90, 90)
        if lat is None:
            return
        lon = ask_number("Longitude", -180, 180)
        if lon is None:
            return
        show_weather(lat, lon)
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye.")
    except UnicodeDecodeError:
        print("Error: invalid characters in input.")    


if __name__ == "__main__":
    main()