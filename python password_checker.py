password = input("Enter Password: ")

has_upper = False
has_digit = False
has_symbol = False

for ch in password:
    if ch.isupper():
        has_upper = True
    elif ch.isdigit():
        has_digit = True
    elif not ch.isalnum():
        has_symbol = True

score = 0

if len(password) >= 8:
    score += 1

if has_upper:
    score += 1

if has_digit:
    score += 1

if has_symbol:
    score += 1

if score <= 2:
    print("Password Strength: WEAK")
elif score == 3:
    print("Password Strength: MEDIUM")
else:
    print("Password Strength: STRONG")
    