# Name: Nick Prouza
# Date: November 30, 2026
# Program Name: Free Shipping and Gift Wrap

# Constants
FREE_SHIPPING_MINIMUM = 50.00
SHIPPING_COST = 5.99
GIFT_WRAP_COST = 3.00

# Input
order_total = float(input("Order total: "))
gift_wrap = input("Gift wrap? (y/n): ")

# Processing
total = order_total

if order_total < FREE_SHIPPING_MINIMUM:
    total += SHIPPING_COST

if gift_wrap.lower() == "y":
    total += GIFT_WRAP_COST

# Output
print(f"Final total: ${total:.2f}")
