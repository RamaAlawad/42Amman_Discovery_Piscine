#!/usr/bin/env python3
import sys


def main():
    param_count = len(sys.argv) - 1

    if param_count == 0:
        print("none")
        return

    print(f"parameters: {param_count}")
    for arg in sys.argv[1:]:
        print(f"{arg}: {len(arg)}")


if __name__ == "__main__":
    main()