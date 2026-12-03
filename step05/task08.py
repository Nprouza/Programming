def print_line(symbol, length):
    line = ''

    for _ in range(length):
        line += symbol

    print(line)


print_line('*', 10)
print_line('-', 15)
print_line('#', 5)
