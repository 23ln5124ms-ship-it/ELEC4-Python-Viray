# Name: Mariel Viray
# Section: IV-BSIT B
# Activity: P6 - Recursion Toolkit
# Date: December 5, 2026

# Base case: n is 0 or 1, return 1
# Recursive call: n * factorial(n - 1)
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

# Base case: n is 0 or 1, return n
# Recursive call: fibonacci(n - 1) + fibonacci(n - 2)
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

print(factorial(5))
print(fibonacci(6))