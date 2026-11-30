# Name: Nick Prouza
# Date: November 30, 2026
# Program Name: Letter Grade

# Input
score = int(input("Score: "))

# Processing and output
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

print(f"Grade: {grade}")
