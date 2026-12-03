def calculate_tip(bill, percent):
    return bill * (percent / 100)

bill = float(input('Bill Amount: '))
percent = float(input('Tip percent: '))

tip = calculate_tip(bill, percent)
total = bill + tip

print(f'Tip: ${tip:.2f}')
print(f'Total ${total:.2f}')
