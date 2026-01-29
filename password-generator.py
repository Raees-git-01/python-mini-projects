import random
import string

def password_generator():
    s1 = string.ascii_uppercase
    s2 = string.ascii_lowercase
    s3 = string.digits
    s4 = string.punctuation

    pass_len = int(input("Enter password length that you want :- "))
    number = input("Include numbers ? (y/n) :- ").lower().strip()
    special_char = input("Include spetial characters ? (y/n) :- ").lower().strip()

    password = s1 + s2

    if number == "y":
        password += s3

    if special_char == "y":
        password += s4

    print("".join(random.choices(password , k= pass_len)))

password_generator()
