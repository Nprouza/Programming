# Name: Nick Prouza
# Date: 12 December
# Program: Price list - ask for prices and prints formatted as $

def get_prices(count):
    prices = []
    for i in range(count):
        price = float(input(f"Price {i +1}: "))
        prices.append(price)
    return prices

def print_prices(prices):
    for i in range (len(prices)):
        print(f"Item {i + 1}: ${prices[i]:.2f}")

prices = get_prices(4)
print_prices(prices)