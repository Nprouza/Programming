# Name: Nick Prouza
# Date: November 30, 2026
# Program Name: Gym Day Pass

# Constants
CHILD_PRICE = 4.00
STUDENT_PRICE = 6.00
ADULT_PRICE = 9.00
WEEKEND_CHARGE = 2.00
TOWEL_PRICE = 1.50

# Input
name = input("Name: ")
age = int(input("Age: "))
day = input("Day of the week: ")
towel = input("Rent a towel? (y/n): ")

# Processing and output
if age < 5 or age > 100:
    print("Error: age must be 5 to 100.")
else:
    if age < 13:
        pass_type = "Child"
        base_price = CHILD_PRICE
    elif age <= 18:
        pass_type = "Student"
        base_price = STUDENT_PRICE
    else:
        pass_type = "Adult"
        base_price = ADULT_PRICE

    total = base_price

    weekend_applies = day.lower() == "saturday" or day.lower() == "sunday"
    towel_applies = towel.lower() == "y"

    print()
    print(f"--- Day Pass for {name} ---")
    print(f"Pass type:  {pass_type}")
    print(f"Base price: ${base_price:.2f}")

    if weekend_applies:
        total += WEEKEND_CHARGE
        print(f"Weekend:    ${WEEKEND_CHARGE:.2f}")

    if towel_applies:
        total += TOWEL_PRICE
        print(f"Towel:      ${TOWEL_PRICE:.2f}")

    print(f"Total:      ${total:.2f}")
