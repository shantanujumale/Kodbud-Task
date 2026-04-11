import re

# Task 5: Password Strength Checker

password = input("Enter your password: ")

# Conditions
length_error = len(password) < 8
digit_error = re.search(r"\d", password) is None
uppercase_error = re.search(r"[A-Z]", password) is None
specialchar_error = re.search(r"[!@#$%^&*(),.?\":{}|<>]", password) is None

# Check strength
if not (length_error or digit_error or uppercase_error or specialchar_error):
    print("Password Strength: Strong")
else:
    print("Password Strength: Weak")
    print("Issues:")
    if length_error:
        print("- Password must be at least 8 characters long")
    if digit_error:
        print("- Password must contain at least one number")
    if uppercase_error:
        print("- Password must contain at least one uppercase letter")
    if specialchar_error:
        print("- Password must contain at least one special character")