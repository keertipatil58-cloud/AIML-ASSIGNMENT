Create a strong code for password authentication using python.


password = input("Create password: ")

has_digit = False

for char in password:
    if char.isdigit():
        has_digit = True

if len(password) >= 6 and has_digit:
    print("Strong enough password ")
else:
    print("Weak password ")