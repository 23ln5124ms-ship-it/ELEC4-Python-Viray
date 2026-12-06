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

# Base case: n is 0 or less, return 0
# Recursive call: n + sum_numbers(n - 1)
def sum_numbers(n):
    if n <= 0:
        return 0
    return n + sum_numbers(n - 1)

# Base case: the list is empty, return False
# Recursive call: search(items[1:], target)
def search(items, target):
    if len(items) == 0:
        return False
    if items[0] == target:
        return True
    return search(items[1:], target)
# Base case: count is 0 or less, return an empty list
# Recursive call: fibonacci_terms(count - 1) plus the next term
def fibonacci_terms(count):
    if count <= 0:
        return []
    terms = fibonacci_terms(count - 1)
    terms.append(fibonacci(count - 1))
    return terms
def main():
    while True:
        print("\n=== Recursion Toolkit ===")
        print("1. Factorial")
        print("2. Fibonacci")
        print("3. Sum of 1 to n")
        print("4. Search a list")
        print("5. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            n = int(input("Enter n: "))
            print("Factorial:", factorial(n))
        elif choice == "2":
            n = int(input("Enter n: "))
            print("Fibonacci number:", fibonacci(n))
            print("First", n, "terms:", fibonacci_terms(n))
        elif choice == "3":
            n = int(input("Enter n: "))
            print("Sum:", sum_numbers(n))
        elif choice == "4":
            items = input("Enter numbers separated by spaces: ").split()
            target = input("Enter the number to find: ")
            print("Found:", search(items, target))
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please pick 1 to 5.")

main()