password = input("Enter your password: ")
length = len(password)
i = 0
uppercase_letter = 0
lowercase_letter = 0
special_character = 0
digit = 0
while i < length:
    if password[i] >= 'A' and password[i] <= 'Z' :
        uppercase_letter = uppercase_letter + 1
    elif password[i] >= 'a' and password[i] <= 'z' :
        lowercase_letter = lowercase_letter + 1
    elif password[i] >= '0' and password[i] <= '9' :
        digit = digit + 1
    else :
        special_character = special_character + 1
    i = i + 1
if uppercase_letter > 0 and lowercase_letter > 0 and length >= 8 and special_character > 0 and digit > 0 :
    print("Password Strength: STRONG")
elif length >= 8 and special_character > 0 and digit > 0 :
    print("Password Strength: MEDIUM")
else :
    print("Password Strength: WEAK")
