# Bank Account Balance Program

import sys

# If initial balance and deposit amount are provided
if len(sys.argv) == 3:
    initial_balance = float(sys.argv[1])
    deposit_amount = float(sys.argv[2])
    print("User provided balance and deposit amount")
else:
    # Default values
    initial_balance = 1000.0
    deposit_amount = 500.0
    print("Default values used")

# Calculate updated balance
updated_balance = initial_balance + deposit_amount

print("Initial Balance:", initial_balance)
print("Deposit Amount:", deposit_amount)
print("Updated Balance:", updated_balance)
