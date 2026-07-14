import random
user_input = input("Enter a input (Rock, Paper, Scissors): ").lower()
computer = random.choice(["rock", "paper", "scissors"])
if user_input == computer:
    print("It's a tie! Both chose", computer)
elif (user_input == "rock" and computer == "scissors"):
    print("user wons! Rock beats Scissors")
elif user_input == "paper" and computer == "rock":
    print("user wons! Paper beats Rock")
elif user_input == "scissors" and computer == "paper":
    print("user wons! Scissors beats Paper")
else:
    print("Computer wins!")