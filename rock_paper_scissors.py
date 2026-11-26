
import random

# Rock, Paper, Scissors Game

choices = ["rock", "paper", "scissors"]

user_score = 0
computer_score = 0
tie_score = 0
total_rounds = 0

print("===================================")
print("     ROCK PAPER SCISSORS GAME")
print("===================================")

while True:

    # 1. Get user's choice
    user_choice = input(
        "\nChoose rock, paper, or scissors (or quit): "
    ).lower().strip()

    if user_choice == "quit":
        break

    if user_choice not in choices:
        print("Invalid choice! Please try again.")
        continue

    # 2. Computer randomly selects a choice
    computer_choice = random.choice(choices)

    print("\nYour choice:", user_choice)
    print("Computer's choice:", computer_choice)

    # 3. Compare choices and decide the winner
    total_rounds += 1

    if user_choice == computer_choice:
        print("Result: It's a tie!")
        tie_score += 1

    elif (
        (user_choice == "rock" and computer_choice == "scissors")
        or
        (user_choice == "paper" and computer_choice == "rock")
        or
        (user_choice == "scissors" and computer_choice == "paper")
    ):
        print("Result: You win this round!")
        user_score += 1

    else:
        print("Result: Computer wins this round!")
        computer_score += 1

    # 4. Display running score
    print("\n----- CURRENT SCORE -----")
    print("Your score:", user_score)
    print("Computer score:", computer_score)
    print("Ties:", tie_score)

# 5. Display final score
print("\n===================================")
print("           FINAL SCORE")
print("===================================")

print("Total rounds played:", total_rounds)
print("Your score:", user_score)
print("Computer score:", computer_score)
print("Total ties:", tie_score)

if user_score > computer_score:
    print("\nCongratulations! You won the game!")

elif computer_score > user_score:
    print("\nComputer won the game!")

elif total_rounds == 0:
    print("\nNo rounds were played.")

else:
    print("\nThe game ended in a tie!")

print("\nThank you for playing!")
