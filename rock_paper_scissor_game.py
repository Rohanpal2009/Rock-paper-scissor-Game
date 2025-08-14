import random

def play():
    choices = ["rock", "paper", "scissors"]
    computer = random.choice(choices)
    player = input("Choose rock, paper, or scissors: ").lower()

    if player not in choices:
        print("Invalid choice. Try again.")
        return

    print(f"You chose: {player}")
    print(f"Computer chose: {computer}")

    if player == computer:
        print("It's a tie!")
    elif (player == "rock" and computer == "scissors") or \
         (player == "paper" and computer == "rock") or \
         (player == "scissors" and computer == "paper"):
        print("You win!")
    else:
        print("You lose!")

if __name__ == "__main__":
    print("=== Rock-Paper-Scissors Game ===")
    while True:
        play()
        again = input("Play again? (y/n): ").lower()
        if again != "y":
            print("Thanks for playing!")
            break
