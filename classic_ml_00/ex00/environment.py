#!/usr/bin/env python3
"""Exercise 00: simulate the outside temperature of a day.

Each second prints one temperature = 30 simulated minutes,
so a full day (48 values) takes about 48 seconds.
"""
import math    # sin() and pi
import random  # small random variations
import sys     # command line arguments and exit
import time    # sleep between two values

# season: (average temperature, amplitude above/below the average)
SEASONS = {
    "winter": (8.0, 5.0),
    "spring": (17.0, 7.0),
    "summer": (27.0, 8.0),
    "autumn": (20.0, 6.0),
}
# The season can also be given as a number
NUMBERS = {"1": "winter", "2": "spring", "3": "summer", "4": "autumn"}


def get_season():
    """Return the season from the arguments, or exit with a usage message."""
    usage = "Usage: python environment.py <winter|spring|summer|autumn or 1-4>"
    # argv[0] is the file name, so we expect exactly 2 elements
    if len(sys.argv) != 2:
        print(usage, file=sys.stderr)  # stderr does not go through the pipe
        sys.exit(1)
    arg = sys.argv[1].lower()          # "Summer" and "summer" are the same
    season = NUMBERS.get(arg, arg)     # turn "3" into "summer"
    if season not in SEASONS:
        print(usage, file=sys.stderr)
        sys.exit(1)
    return season


def get_temperature(season, hour):
    """Sine wave: coldest at 03:00, hottest at 15:00, plus some noise."""
    average, amplitude = SEASONS[season]
    # "hour - 9" shifts the wave so that its peak is at 15:00
    wave = math.sin(2 * math.pi * (hour - 9) / 24)
    noise = random.uniform(-0.3, 0.3)
    return average + amplitude * wave + noise


def main():
    season = get_season()
    hour = 0.0  # the simulation starts at midnight
    try:
        while True:  # runs until the user stops it
            # flush=True sends the value immediately, even through a pipe
            print(round(get_temperature(season, hour), 1), flush=True)
            hour = (hour + 0.5) % 24  # +30 minutes, back to 0 after 23.5
            time.sleep(1)
    except KeyboardInterrupt:  # Ctrl+C: stop without a traceback
        sys.exit(0)


if __name__ == "__main__":
    main()
