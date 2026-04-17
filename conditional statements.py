# Example of condition statements and nested loops in Python

# 1. if / elif / else example
number = 7
if number > 0:
    print("The number is positive.")
elif number < 0:
    print("The number is negative.")
else:
    print("The number is zero.")

# 2. if / elif / else with string comparison
color = "yellow"
if color == "red":
    print("Stop")
elif color == "yellow":
    print("Get ready")
else:
    print("Go")

# 3. Nested loops example
for i in range(1, 4):
    for j in range(1, 4):
        if i == j:
            print(f"i and j are equal: {i}")
        else:
            print(f"i={i}, j={j}")
    print("---")

# 4. Loop with if / else example
numbers = [2, 5, 8, 11, 14]
for num in numbers:
    if num % 2 == 0:
        print(f"{num} is even")
    else:
        print(f"{num} is odd")
