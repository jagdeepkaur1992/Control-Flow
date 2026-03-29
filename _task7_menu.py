# Task 7: Mini Problem - Menu Using Functions

prices_list = []

# Function to add price
def add_price(prices_list, price):
    prices_list.append(price)

# Function to calculate average
def get_average_price(prices_list):
    if len(prices_list) == 0:
        return 0
    return sum(prices_list) / len(prices_list)

# Function to get max price
def get_max_price(prices_list):
    if len(prices_list) == 0:
        return 0
    return max(prices_list)


# Menu
while True:
    print("\n1 - Add price")
    print("2 - Show average price")
    print("3 - Show highest price")
    print("4 - Quit")

    choice = input("Enter choice: ")

    if choice == "1":
        price = float(input("Enter price: "))
        add_price(prices_list, price)

    elif choice == "2":
        print("Average Price:", get_average_price(prices_list))

    elif choice == "3":
        print("Highest Price:", get_max_price(prices_list))

    elif choice == "4":
        print("Exiting...")
        break

    else:
        print("Invalid choice")