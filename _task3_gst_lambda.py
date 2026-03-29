# Task 3: Lambda Function - GST Calculator

# GST 18%
gst = lambda price: price + (0.18 * price)

# Test
print("GST on 100:", gst(100))  # Expected: 118


# Extra (GST + Discount)
final_price = lambda price: (price + 0.18 * price) - (0.10 * price)

print("Final Price after GST + 10% discount:", final_price(100))