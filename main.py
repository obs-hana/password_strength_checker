import string

print("Welcome to Password Strength Checker!")
print("Let's see how strong your password is:")

score = 0

valid_length = False

while valid_length == False:

    password = input("Please, Enter Your Password:")

    if len(password) >= 8:

        valid_length = True
        
        score += 1

    else:

        print("Error: Password is too short. minimum length is 8 characters.")    


has_upper = any(character.isupper() for character in password)

if has_upper == True:

    score += 1

has_lower = any(character.islower() for character in password)

if has_lower == True:

        score += 1    

has_num = any(character.isdigit() for character in password)

if has_num == True:

    score += 1

special_characters = string.punctuation

has_special = any(character in special_characters for character in password)

if has_special == True:

     score += 1

if score == 5:
    print(f"Score: {score}")
    print("Password Strength: Strong\nGreat! Your password is secure")

if score in range(3, 5):
    print(f"Score: {score}")
    print("Password Strength: Medium\nYour password is good, but it could be stronger.")

if score in range(0, 3):
    print(f"Score: {score}")
    print("Password Strength: Weak\nTry using a mix of uppercase letters, lowercase letters, numbers and special characters.")





