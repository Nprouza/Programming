# Name: Nick Prouza
# Date: November 30, 2026
# Add numbers until zero

total = 0

number = int(input('Enter a number (0 to stop): '))
while number != 0:
    total += number 
    number = int(input('Enter a number (0 to stop): '))
print('The total is:', total)
