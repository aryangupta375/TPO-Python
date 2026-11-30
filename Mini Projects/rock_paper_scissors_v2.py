import random

print("Let's Begin the Game")
print("Instructions: Choose Rock, Paper or Scissors. Type 'q' to quit.")
print("Rules: Rock beats Scissors, Scissors beats Paper, Paper beats Rock.")

choices = ["rock", "paper", "scissors"]

while True:
    player_choice = input("Enter rock/paper/scissors or 'q' to quit: ").lower()

    if player_choice == "q":
        print("Thanks for playing!")
        break
    elif player_choice not in choices:
        print("Invalid choice. Please choose rock, paper or scissors.")
        continue
    else:
        computer_choice = random.choice(choices)
        print("Computer chose:", computer_choice)

        if player_choice == computer_choice:
            print("It's a tie!")
        elif player_choice == "rock" and computer_choice == "scissors":
            print("You win!")
        elif player_choice == "paper" and computer_choice == "rock":
            print("You win!")
        elif player_choice == "scissors" and computer_choice == "paper":
            print("You win!")
        else:
            print("Computer wins!")