import random


rock = 1
paper = 2
scissor = 3

computer_choice = random.randint(1, 3)

your_choice = int(input("Enter your choice (1=Rock, 2=Paper, 3=Scissor): "))

if your_choice == rock:
    print("You chose Rock")
elif your_choice == paper:
    print("You chose Paper")
elif your_choice == scissor:
    print("You chose Scissor")
else:
    print("Invalid choice")

if computer_choice == rock:
    print("Computer chose Rock")
elif computer_choice == paper:
    print("Computer chose Paper")
elif computer_choice == scissor:
    print("Computer chose Scissor")



if your_choice == computer_choice:
    print("Match draw! Play again.")
elif (your_choice == rock and computer_choice == scissor) or \
     (your_choice == paper and computer_choice == rock) or \
     (your_choice == scissor and computer_choice == paper):
    print("🎉 You win!")
else:
    print("😢 You lose.")
