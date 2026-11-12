hangManAscii = [
    """
     ------
     |    |
          |
          |
          |
          |
    ======
    """,
    """
     ------
     |    |
     O    |
          |
          |
          |
    ======
    """,
    """
     ------
     |    |
     O    |
     |    |
          |
          |
    ======
    """,
    """
     ------
     |    |
     O    |
    /|    |
          |
          |
    ======
    """,
    """
     ------
     |    |
     O    |
    /|\\   |
          |
          |
    ======
    """,
    """
     ------
     |    |
     O    |
    /|\\   |
    /    |
          |
    ======
    """,
    """
     ------
     |    |
     O    |
    /|\\   |
    / \\   |
          |
    ======
    """,
]

chars = []
word = []

from getpass import getpass


def play():
    global chars, word

    secret = getpass("Player 1 - Enter secret word: ", echo_char="*").lower().strip()

    while not secret.isalpha():
        secret = getpass("Enter a valid word: ", echo_char="*").lower().strip()

    chars = []
    word = list(secret)
    mistakes = 0

    while mistakes < len(hangManAscii) - 1:
        print(hangManAscii[mistakes])

        for letter in word:
            if letter in chars:
                print(letter, end=" ")
            else:
                print("_", end=" ")

        print()

        if all(letter in chars for letter in word):
            print("You won!")
            return

        guess = input("Player 2 - Guess a letter: ").lower().strip()

        if len(guess) != 1 or not guess.isalpha():
            print("Enter a single letter!")
            continue

        if guess in chars:
            print("Already guessed!")
            continue

        chars.append(guess)

        if guess not in word:
            mistakes += 1

    print(hangManAscii[mistakes])
    print("Game over! The word was:", secret)


play()
