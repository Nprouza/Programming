def calculate_area(width, height):
    return width * height


def calculate_perimeter(width, height):
    return 2 * (width + height)


width = float(input('Width: '))
height = float(input('Height: '))

print(f'Area:      {calculate_area(width, height):g}')
print(f'Perimeter: {calculate_perimeter(width, height):g}')
