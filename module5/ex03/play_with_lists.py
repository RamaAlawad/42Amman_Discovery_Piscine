#!/usr/bin/env python3

original = [2, 8, 9, 48, 8, 22, -12, 2]
new_list = []

for num in original:
    if num > 5:
        new_list.append(num + 2)

unique_values = set(new_list)

print(original)
print(unique_values)