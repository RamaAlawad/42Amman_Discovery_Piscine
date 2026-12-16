#!/usr/bin/env python3
import sys


def main():
    if len(sys.argv) != 3:
        print("none")
        return

    try:
        start = int(sys.argv[1])
        end = int(sys.argv[2])
    except ValueError:
        print("none")
        return

    if not (start < end):
        print("none")
        return

    values = list(range(start, end + 1))
    print(values)


if __name__ == "__main__":
    main()