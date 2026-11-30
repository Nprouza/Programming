# Name: Nick Prouza
# Date: November 30, 2026
# Program Name: Check the Range First

# Input
rating = int(input("Rating (1-5): "))

# Processing and output
if rating < 1 or rating > 5:
    print("Error: rating must be 1 to 5.")
else:
    print(f"Thanks for the rating of {rating}!")
