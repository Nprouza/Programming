hours = int(input('Hours you worked: '))

print(f'Hours worked: {hours}')

if hours > 40:
    print('Overtime')
else:
    print('No overtime')