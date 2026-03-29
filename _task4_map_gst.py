# Task 4: Apply GST to List using map()

prices = [100, 250, 400, 1200, 50]

# GST lambda
gst = lambda price: price + (0.18 * price)

# Apply GST to all prices
prices_with_gst = list(map(gst, prices))

print("Original Prices:", prices)
print("Prices after GST:", prices_with_gst)