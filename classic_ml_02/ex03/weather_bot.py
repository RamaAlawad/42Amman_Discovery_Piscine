#!/usr/bin/env python3
import re
import requests

GEO_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"

KEYWORDS = {"weather", "temperature", "sky", "cloud", "clouds", "cloudy",
            "humidity", "humid", "wind", "windy", "hot", "cold"}

NOISE = KEYWORDS | {
    "a", "about", "and", "are", "at", "be", "can", "could", "current",
    "currently", "do", "does", "for", "give", "how", "how's", "i", "in",
    "is", "it", "know", "like", "me", "moment", "now", "of", "outside",
    "please", "right", "show", "tell", "the", "there", "today", "tonight",
    "to", "want", "what", "what's", "you",
}


def get_words(question):
    return re.findall(r"[^\W\d_]+(?:['’-][^\W\d_]+)*", question.lower())


def find_city_name(words):
    for i in range(len(words) - 1, -1, -1):
        if words[i] in ("in", "at", "for"):
            after = [w for w in words[i + 1:] if w not in NOISE]
            if after:
                return " ".join(after)
    return " ".join(w for w in words if w not in NOISE)


def get_json(url, params):
    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    return response.json()


def describe_sky(cover):
    if cover < 10:
        return "there are no clouds in the sky"
    if cover < 50:
        return "there are a few clouds in the sky"
    return "there are a lot of clouds in the sky"


def answer(question):
    words = get_words(question)
    if not KEYWORDS.intersection(words):
        return "Sorry, I can only answer questions about the weather."
    name = find_city_name(words)
    if not name:
        return "Please tell me the location, e.g. weather in Paris."
    results = get_json(GEO_URL, {"name": name, "count": 1}).get("results")
    if not results:
        return f"Sorry, I could not find '{name}'."
    place = results[0]
    params = {
        "latitude": place["latitude"],
        "longitude": place["longitude"],
        "current": "temperature_2m,relative_humidity_2m,cloud_cover,wind_speed_10m",
    }
    now = get_json(WEATHER_URL, params)["current"]
    return (f"The current weather in {place['name']} is a temperature of "
            f"{now['temperature_2m']} degrees (C), a humidity of "
            f"{now['relative_humidity_2m']}%, {describe_sky(now['cloud_cover'])} "
            f"and a wind of {now['wind_speed_10m']}km/h.")


def main():
    print("Ask me about the weather (type 'exit' to quit).")
    while True:
        try:
            question = input("Ask?: ").strip()
            if question.lower() in ("exit", "quit"):
                break
            print(answer(question))
        except (KeyboardInterrupt, EOFError):
            print()
            break
        except (requests.RequestException, ValueError, KeyError, TypeError):
            print("Error: could not process your request.")


if __name__ == "__main__":
    main()