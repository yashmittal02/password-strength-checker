import re

def check_password(password):
    strength = 0

    # Length check
    if len(password) >= 8:
        strength += 1

    # Uppercase check
    if re.search("[A-Z]", password):
        strength += 1

    # Lowercase check
    if re.search("[a-z]", password):
        strength += 1

    # Number check
    if re.search("[0-9]", password):
        strength += 1

    # Special character check
    if re.search("[!@#$%^&*(),.?\":{}|<>]", password):
        strength += 1

    # Strength result
    if strength <= 2:
        return "Weak Password"
    elif strength <= 4:
        return "Medium Password"
    else:
        return "Strong Password"


# User Input
password = input("Enter your password: ")

# Function Call
result = check_password(password)

# Output
print("Password Strength:", result)