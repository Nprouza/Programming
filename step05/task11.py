def bigger(a, b):
    if a > b:
        return a
    else:
        return b


first = float(input('First number: '))
second = float(input('Second number: '))

print(f'The bigger number is {bigger(first, second):g}')
