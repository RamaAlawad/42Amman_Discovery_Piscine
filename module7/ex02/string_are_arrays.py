#!/usr/bin/env python3
import sys


def main():
    if len(sys.argv) != 2:
        print("none")
        return

    text = sys.argv[1]
    z_count = 0

    for char in text:
        if char == "z":
            z_count += 1

    if z_count == 0:
        print("none")
    else:
        print("z" * z_count)


if __name__ == "__main__":
    main()