def calculate_total(price, quantity):
    return price * quantity


def main():
    item = input('Item: ')
    price = float(input('Price: '))
    quantity = int(input('Quantity: '))
    total = calculate_total(price, quantity)

    print(f'{quantity} {item} cost ${total:.2f}')


if __name__ == '__main__':
    main()
