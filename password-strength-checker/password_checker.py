import re
def checkpasswordstrength(password):
    points = 0

    if len(password) >= 8:
        points += 1
    if re.search(r"[A-Z]", password):
        points += 1
    if re.search(r"[a-z]", password):
        points += 1
    if re.search(r"[0-9]", password):
        points += 1
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        points += 1

    if points <= 2:
        return "Weak"
    elif points <= 4:
        return "Medium"
    else:
        return "Strong"

password = input("Enter password: ")
print("Strength:", checkpasswordstrength(password))