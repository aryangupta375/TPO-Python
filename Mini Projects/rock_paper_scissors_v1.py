# random lets the computer pick its choice by chance
import random

print("Welcome to Rock, Paper, Scissors Game!")
print("Type 'rock', 'paper' or 'scissors' to play. Type 'q' to quit.")

choices = ["rock", "paper", "scissors"]

# This loop keeps the game running until the player quits
while True:
    # lower() makes the typed text small letters
    player = input("Choose rock, paper or scissors (or q to quit): ").lower()

    if player == "q":
        print("Thanks for playing!")
        break

    # If the choice is not in the list, ask again
    if player not in choices:
        print("Invalid choice. Try again.")
        continue

    # Computer picks one item from the list randomly
    computer = random.choice(choices)
    print("Computer chose:", computer)

    if player == computer:
        print("It's a tie!")
    elif player == "rock" and computer == "scissors":
        print("You win!")
    elif player == "paper" and computer == "rock":
        print("You win!")
    elif player == "scissors" and computer == "paper":
        print("You win!")
    else:
        print("Computer wins!")