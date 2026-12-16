#!/usr/bin/python3
import sys


def main():
    if len(sys.argv) != 2:
        print("none")
        return

    expected = sys.argv[1]
    guess = input("What was the parameter? ")

    if guess == expected:
        print("Good job!")
    else:
        print("Nope, sorry...")


if __name__ == "__main__":
    main()