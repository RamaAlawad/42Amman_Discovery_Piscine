#!/usr/bin/env python3

i = 0
while i <= 10:
    line = "Table of " + str(i) + ":"
    j = 0
    while j <= 10:
        line += " " + str(i * j)
        j += 1
    print(line)
    i += 1
