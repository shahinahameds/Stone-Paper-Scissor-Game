#Stone,Paper,Scissor Game

import random
choices=["stone","paper","scissor"]
print("Welcome to the game")
while True:
#Get player Choice    
    hum=input("Enter stone or paper or scissor or quit:").lower()
#lower() converts all uppercase to lower, like STONE or Stone = stone    
    if hum=='quit':
        print("Goodbye")
        break
    if hum not in choices:
        print("Invalid choice")
        continue
#Computer Choice    
    computer_choice=random.choice(choices)
    print(f"Computer chooses: {computer_choice}")
#Determine the winner
    if hum==computer_choice:
        print("Its a tie")
    elif (hum=="stone" and computer_choice=="scissor") or \
         (hum=="paper" and computer_choice=="stone") or \
         (hum=="scissor" and computer_choice=="paper"):
        print("You win")
    else:
        print("You lose and computer wins")   