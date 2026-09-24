import random


def play():
    print("Dice Roller")

    while True:
        sides = int(input("\nHow many sides? "))
        dice = int(input("How many dice? "))
        total = 0

        print("\nYou rolled: ")

        for i in range(dice):
            roll = random.randint(1, sides)
            total += roll
            print(roll)

        print(f"Total: {total}")

        again = input("\nRoll again? (y/n): ").lower()

        if again != "y":
            print("Goodbye!")
            break
