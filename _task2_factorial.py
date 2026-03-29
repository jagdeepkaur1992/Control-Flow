# Task 2: Recursive Function - Factorial Utility

def factorial(n):
    # Negative number check
    if n < 0:
        print("Error: Factorial not defined for negative numbers")
        return None

    # Base cases
    if n == 0 or n == 1:
        return 1

    # Recursive case
    return n * factorial(n - 1)


# Testing
print("Factorial 5:", factorial(5))   # 120
print("Factorial 0:", factorial(0))   # 1
print("Factorial -3:", factorial(-3)) # Error