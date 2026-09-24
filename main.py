import diceRoller
import numberGuessingGame
import rockPaperScissors

print("Python Practice")
print("1. Number Guessing")
print("2. Rock, Paper; Scissors")
print("3. Dice Roller")

choice = input("Choose: ")

if choice == "1":
    numberGuessingGame.play()
elif choice == "2":
    rockPaperScissors.play()
elif choice == "3":
    diceRoller.play()
else:
    print("Invalid choice")
