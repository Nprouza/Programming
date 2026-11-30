# Name: Nick Prouza
# Date: November 30, 2026
# Program Name: Late Fee

# Constant
MAX_FEE = 5.00
DAILY_FEE = 0.25

# Input
days_late = int(input("Days late: "))

# Processing
fee = days_late * DAILY_FEE

if fee > MAX_FEE:
    fee = MAX_FEE

# Output
print(f"Late fee: ${fee:.2f}")
