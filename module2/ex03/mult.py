print("Enter the first number:")
first = float(input())
print("Enter the second number:")
second = float(input())

result = first * second


a_str = int(first) if first.is_integer() else first
b_str = int(second) if second.is_integer() else second
res_str = int(result) if result.is_integer() else result

print(f"{a_str} x {b_str} = {res_str}")

if result > 0:
    print("The result is positive.")
elif result < 0:
    print("The result is negative.")
else:
    print("The result is 0")
