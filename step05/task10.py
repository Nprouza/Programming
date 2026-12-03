def to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32


print('Celsius  Fahrenheit')

for celsius in range(0, 101, 20):
    fahrenheit = to_fahrenheit(celsius)
    print(f'{celsius:<9}{fahrenheit:.1f}')
