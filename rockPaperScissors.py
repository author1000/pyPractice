import random


def play():
    choices = ["rock", "paper", "scissors"]

    print("Rock, paper, scissors!")
    print("Type 'quit' to stop.")

    while True:
        player = input("\nRock, paper or scissors? ").lower()

        if player == "quit":
            print("Thanks for playing!")
            break

        if player not in choices:
            print("Invalid choice!")
            continue

        computer = random.choice(choices)

        print(f"You chose: {player}")
        print(f"Computer chose: {computer}")

        if player == computer:
            print("It's a draw!")
        elif (
            (player == "rock" and computer == "scissors")
            or (player == "paper" and computer == "rock")
            or (player == "scissors" and computer == "paper")
        ):
            print("You win!")
        else:
            print("Computer wins!")
