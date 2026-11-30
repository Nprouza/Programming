# Name: Nick Prouza
# Date: November 30, 2026
# Program Name: Member Price

# Input
club_member = input("Club member? (y/n): ")

# Processing and output
if club_member.lower() == "y":
    grade = int(input("Grade: "))

    if grade == 12:
        price = 3
    else:
        price = 5
else:
    price = 8

print(f"Your price: ${price}")
