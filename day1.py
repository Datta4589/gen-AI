import time
from datetime import datetime

def sum_of_list(numbers):
    total = 0
    for num in numbers:
        total += num
    return total

def sum_of_even_numbers(numbers):
    total = 0
    for num in numbers:
        if num % 2 == 0:
            total += num
    return total

def sum_of_odd_numbers(numbers):
    total = 0
    for num in numbers:
        if num % 2 != 0:
            total += num
    return total

def is_palindromic_number(num):
    return str(num) == str(num)[::-1]

def palindromic_numbers_in_range(start, end):
    return [num for num in range(start, end + 1) if is_palindromic_number(num)]

def arithmetic_operations(a, b):
    return {
        'add': a + b,
        'subtract': a - b,
        'multiply': a * b,
        'divide': a / b if b != 0 else None,
        'modulus': a % b if b != 0 else None,
        'power': a ** b,
    }

def spell_in_japanese(name):
    # Simple katakana representation for the romanized name
    name = name.upper()
    if name == 'DATTARAJ':
        return 'ダッタラジ'
    return name

def spell_in_english_display(name):
    # Return the name in a Latin-character display format
    name = name.upper()
    if name == 'DATTARAJ':
        return 'DATTARAJ'
    return name

def compare_numbers(a, b):
    if a > b:
        return f"{a} is greater than {b}"
    elif a < b:
        return f"{a} is less than {b}"
    else:
        return f"{a} is equal to {b}"

def display_current_time(duration_seconds=10):
    end_time = time.time() + duration_seconds
    try:
        while time.time() < end_time:
            now = datetime.now().strftime("%H:%M:%S")
            print(f"Current time: {now}", end="\r", flush=True)
            time.sleep(1)
        print()
    except KeyboardInterrupt:
        print("\nTime display stopped by user.")

# Example usage:
print(sum_of_list([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]))  # Output: 55
print(sum_of_even_numbers([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]))  # Output: 30
print(sum_of_odd_numbers([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]))  # Output: 25
print(palindromic_numbers_in_range(1, 200))  # Display all palindromic numbers from 1 to 200
print(arithmetic_operations(10, 3))  # Output: {'add': 13, 'subtract': 7, 'multiply': 30, 'divide': 3.3333..., 'modulus': 1, 'power': 1000}
print(compare_numbers(10, 5))  # Output: 10 is greater than 5
print(compare_numbers(4, 8))  # Output: 4 is less than 8
print("Japanese spelling of sneha:", spell_in_japanese('sneha'))  # Output:
print("Starting live clock for 10 seconds...")
display_current_time(10)
