from random import randint
a = randint(1,100)
attempts = 0
num = -1

while a != num:
    attempts += 1
    num = int(input("Guess a Number :- "))

    if num > a :
        print("Lower Number Please.")

    if num < a:
        print("Higher Number please.")

print(f"your guess {a} number in {attempts} attemps")


