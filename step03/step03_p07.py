# Name: Nick Prouza
# Date: November 30, 2026
# Program Name: Secret Word

# Constant
SECRET = "python"

# Input
guess = input("Guess the word: ")

# Processing and output
if guess.lower() == SECRET:
    print("Correct!")
else:
    print("Wrong guess.")
