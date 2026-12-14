# Exception handling in Python

import math


# try, except, else, finally
def divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("Cannot divide by zero")
    except TypeError:
        print("Both values must be numbers")
    else:
        print("Result:", result)
    finally:
        print("Finally block executed")


divide(10, 2)
divide(10, 0)
divide(10, "a")


# Common exceptions
print()
try:
    int("abc")
except ValueError as e:
    print("ValueError:", e)

try:
    numbers = [1, 2, 3]
    print(numbers[5])
except IndexError as e:
    print("IndexError:", e)

try:
    student = {"name": "Ali"}
    print(student["age"])
except KeyError as e:
    print("KeyError:", e)

try:
    print("age: " + 20)
except TypeError as e:
    print("TypeError:", e)


# raise
print()
try:
    age = -5
    if age < 0:
        raise ValueError("age cannot be negative")
except ValueError as e:
    print("ValueError:", e)


# Overflow
print()
try:
    print(math.exp(1000))
except OverflowError as e:
    print("OverflowError:", e)

try:
    print(2.0 ** 10000)
except OverflowError as e:
    print("OverflowError:", e)

print("1e308 * 10 =", 1e308 * 10)


# Underflow
# For floats there is no error, a very small value becomes 0.0
print()
print("1e-320 * 1e-10 =", 1e-320 * 1e-10)
print("math.exp(-1000) =", math.exp(-1000))
