
print("Welcome to password strength cheaker!")
print("Let's see how strong your password is:")

password = input("Please, Enter Your Password:")

score = 0

if len(password) >= 8:
        
    score += 1

has_upper = any(character.isupper() for character in password)

if has_upper == True:

    score += 1

has_lower = any(character.islower() for character in password)

if has_lower == True:

        score += 1    

has_num = any(character.isdigit() for character in password)

if has_num == True:

    score += 1

import string

special_characters = string.punctuation

has_special = any(character in special_characters for character in password)

if has_special == True:

     score += 1

if score == 5:

    print("strong")

if score in range(3, 5):

    print("medium")

if score in range(0, 3):

    print("weak")





