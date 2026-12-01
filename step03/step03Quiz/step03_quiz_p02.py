age = int(input('What is your age: '))

print(f'Age: {age}')

if age < 12:
    print('Ticket price: $5')
elif age >= 65:
    print('Ticket price: $6')
else:
    print('Ticket price: $10')