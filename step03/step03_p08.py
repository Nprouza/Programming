# Name: Nick Prouza
# Date: November 30, 2026
# Program Name: Bigger Number

# Input
first = float(input("First number: "))
second = float(input("Second number: "))

# Processing and output
if first > second:
    print(f"{first:g} is bigger.")
elif second > first:
    print(f"{second:g} is bigger.")
else:
    print("They are equal.")
