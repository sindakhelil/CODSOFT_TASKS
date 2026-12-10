
import random

choices = ["rock", "paper", "scissors"]

user_score = 0
computer_score = 0
ties = 0

print("===== ROCK PAPER SCISSORS GAME =====")

while True:
    print("\nChoose your option:")
    print("1. Rock")
    print("2. Paper")
    print("3. Scissors")

    user_choice = input("Enter your choice: ").lower().strip()

    if user_choice not in choices:
        print("Invalid choice! Please choose rock, paper, or scissors.")
        continue

    computer_choice = random.choice(choices)

    print("\nYour choice:", user_choice)
    print("Computer choice:", computer_choice)

    if user_choice == computer_choice:
        print("It's a tie!")
        ties += 1

    elif (
        (user_choice == "rock" and computer_choice == "scissors")
        or (user_choice == "scissors" and computer_choice == "paper")
        or (user_choice == "paper" and computer_choice == "rock")
    ):
        print("Congratulations! You win!")
        user_score += 1

    else:
        print("Sorry! Computer wins!")
        computer_score += 1

    print("\n===== SCORE =====")
    print("Your score:", user_score)
    print("Computer score:", computer_score)
    print("Ties:", ties)

    play_again = input("\nDo you want to play again? (yes/no): ").lower().strip()

    if play_again != "yes":
        print("\n===== FINAL SCORE =====")
        print("Your score:", user_score)
        print("Computer score:", computer_score)
        print("Ties:", ties)
        print("Thank you for playing!")
        break
