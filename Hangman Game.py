import random

words = ["apple", "tiger", "python", "chair", "planet"]

hangman = [
"""
 +---+
 |   |
     |
     |
     |
     |
=========
""",
"""
 +---+
 |   |
 O   |
     |
     |
     |
=========
""",
"""
 +---+
 |   |
 O   |
 |   |
     |
     |
=========
""",
"""
 +---+
 |   |
 O   |
/|   |
     |
     |
=========
""",
"""
 +---+
 |   |
 O   |
/|\  |
     |
     |
=========
""",
"""
 +---+
 |   |
 O   |
/|\  |
/    |
     |
=========
""",
"""
 +---+
 |   |
 O   |
/|\  |
/ \  |
     |
=========
"""
]

word = random.choice(words)

guessed = []
wrong = 0

print("=" * 35)
print("      HANGMAN GAME")
print("=" * 35)
print("Guess the hidden word.")
print("You have 6 wrong chances.")
print()

while wrong < 6:

    print(hangman[wrong])

    display = ""

    for letter in word:
        if letter in guessed:
            display += letter + " "
        else:
            display += "_ "

    print("Word :", display)
    print("Guessed Letters :", guessed)
    print("Wrong Chances Left :", 6 - wrong)

    if "_" not in display:
        print("\nCongratulations!")
        print("You guessed the word:", word)
        break

    guess = input("\nEnter a letter : ").lower()

    if len(guess) != 1:
        print("Enter only one letter.")
        continue

    if guess in guessed:
        print("You already entered this letter.")
        continue

    guessed.append(guess)

    if guess in word:
        print("Correct Guess!")
    else:
        print("Wrong Guess!")
        wrong += 1

if wrong == 6:
    print(hangman[6])
    print("\nGame Over!")
    print("The correct word was:", word)

print("\nThank You for Playing!")