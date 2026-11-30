# Name: Nick Prouza
# Date: November 30, 2026
# Program Name: Can They Drive

# Input
age = int(input("Age: "))
permit = input("Have a permit? (y/n): ")

# Processing and output
if age >= 15 and permit.lower() == "y":
    print("You can drive with an adult.")
else:
    print("Not yet.")
