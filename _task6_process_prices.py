# Task 6: Combined Utility Function

def process_prices(prices):
    # Apply 10% discount using map + lambda
    discounted_prices = list(map(lambda x: x - (x * 0.10), prices))

    # Filter prices above 300
    filtered_prices = list(filter(lambda x: x > 300, discounted_prices))

    return discounted_prices, filtered_prices


# Testing
d, f = process_prices([100, 500, 900, 50, 750])

print("Discounted Prices:", d)
print("Filtered Prices (>300):", f)