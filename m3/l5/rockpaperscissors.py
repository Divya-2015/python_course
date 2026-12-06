import random
choices = ["rock","paper", "scissors"]
computer = random.choice(choices)
user = input("choice rock, paper, or scissors: ")
print(computer)
if computer == user:
    print("it is a tie")
elif computer == "paper" and user == "rock":
    print("computer wins")
elif computer == "rock" and user == "scissors":
    print("computer wins")
elif computer == "scissors" and user == "paper":
    print("computer wins")
else:
    print("user wins")
