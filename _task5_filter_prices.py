# Task 5: Filter Expensive Products

prices = [100, 250, 400, 1200, 50, 2000, 850]

# Prices > 500
above_500 = list(filter(lambda x: x > 500, prices))

# Prices <= 500
below_equal_500 = list(filter(lambda x: x <= 500, prices))

print("Prices > 500:", above_500)
print("Prices <= 500:", below_equal_500)