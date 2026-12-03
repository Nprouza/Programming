# Pizza Order Program
# Input: Customer name and number of pizzas.
# Processing: Calculate subtotal and tax.
# Output: A formatted pizza order receipt.

PIZZA_PRICE = 11.99
TAX_RATE = 0.0675


def get_pizza_count():
    # Purpose: Ask until the user enters a valid pizza count.
    # Parameters: None.
    # Returns: The valid number of pizzas.
    while True:
        count = int(input('How many pizzas? (1-10): '))

        if 1 <= count <= 10:
            return count

        print('Please enter 1 to 10.')


def calculate_subtotal(pizzas):
    # Purpose: Calculate the pizza subtotal.
    # Parameters: pizzas - number of pizzas.
    # Returns: The subtotal.
    return pizzas * PIZZA_PRICE


def calculate_tax(subtotal):
    # Purpose: Calculate the sales tax.
    # Parameters: subtotal - order subtotal.
    # Returns: The tax amount.
    return subtotal * TAX_RATE


def print_receipt(name, pizzas, subtotal, tax):
    # Purpose: Print the formatted receipt.
    # Parameters: name, pizzas, subtotal, and tax.
    # Returns: None.
    total = subtotal + tax

    print(f'\n--- Order for {name} ---')
    print(f'Pizzas:    {pizzas}')
    print(f'Subtotal:  ${subtotal:.2f}')
    print(f'Tax:       ${tax:.2f}')
    print(f'Total:     ${total:.2f}')


def main():
    name = input('Name for the order: ')
    pizzas = get_pizza_count()
    subtotal = calculate_subtotal(pizzas)
    tax = calculate_tax(subtotal)
    print_receipt(name, pizzas, subtotal, tax)


if __name__ == '__main__':
    main()
