#!/usr/bin/env python3
"""Exercise 01: an expert system that controls the air conditioning.

Reads one outside temperature per line from standard input and prints:
outside temperature - action - indoor temperature
"""
import math  # isfinite()
import sys   # arguments, stdin, stderr

AC_STEP = 0.5     # indoor change per slice when heating or cooling
DRIFT_STEP = 0.25 # indoor change toward outside when the AC is off


def get_thresholds():
    """Read <min> <max> from the command line, or exit with a message."""
    usage = "Usage: python expert_system.py <min> <max>   (min < max)"
    try:
        # unpacking fails if there are not exactly 2 arguments
        low, high = [float(arg) for arg in sys.argv[1:]]
    except ValueError:
        print(usage, file=sys.stderr)
        sys.exit(1)
    if not (math.isfinite(low) and math.isfinite(high) and low < high):
        print(usage, file=sys.stderr)
        sys.exit(1)
    return low, high


def choose_action(action, indoor, low, high):
    """The rules (knowledge base). 'action' is the current state."""
    target = (low + high) / 2  # middle of the comfort zone
    if indoor < low:           # too cold: start heating
        return "heating"
    if indoor > high:          # too hot: start cooling
        return "cooling"
    if action == "heating" and indoor < target:
        return "heating"       # keep heating until the middle
    if action == "cooling" and indoor > target:
        return "cooling"       # keep cooling until the middle
    return "nothing"


def update_indoor(action, indoor, outside):
    """Apply the effect of one time slice on the indoor temperature."""
    if action == "heating":
        return indoor + AC_STEP
    if action == "cooling":
        return indoor - AC_STEP
    # AC is off: move toward outside, without going past it
    if indoor < outside:
        return min(indoor + DRIFT_STEP, outside)
    return max(indoor - DRIFT_STEP, outside)


def main():
    low, high = get_thresholds()
    indoor = None       # unknown until the first value arrives
    action = "nothing"  # initial state
    try:
        for line in sys.stdin:  # one value per line
            try:
                outside = float(line)
            except ValueError:
                outside = math.nan
            if not math.isfinite(outside):  # skip bad lines, do not crash
                print("Ignored invalid input:", line.strip(), file=sys.stderr)
                continue
            if indoor is None:
                indoor = outside  # at the beginning indoor = outside
            action = choose_action(action, indoor, low, high)
            indoor = update_indoor(action, indoor, outside)
            print(f"{outside} - {action} - {round(indoor, 2)}", flush=True)
    except KeyboardInterrupt:  # Ctrl+C: stop without a traceback
        sys.exit(0)


if __name__ == "__main__":
    main()
