# Task 1: Basic Function - Price After Discount

def apply_discount(price, discount_percent=5):
    # Ensure discount does not exceed 60%
    if discount_percent > 60:
        discount_percent = 60

    discount = (price * discount_percent) / 100
    final_price = price - discount

    return final_price


# Testing
print("Test 1:", apply_discount(1000, 10))  # Expected: 900
print("Test 2:", apply_discount(500))       # Default 5% → 475