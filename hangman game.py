import random

# List of predefined words
words = ["apple", "tiger", "python", "flower", "orange"]

# Hangman stages (0 to 6 wrong guesses)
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
/|\\ |
/    |
     |
=========
""",
"""
 +---+
 |   |
 O   |
/|\\ |
/ \\ |
     |
=========
"""
]

# Randomly choose one word
word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Count wrong guesses
wrong_guesses = 0

print("Welcome to Hangman Game!")
print("Guess the hidden word.")
print("You have 6 chances.\n")

# Game Loop
while wrong_guesses < 6:

    # Display current hangman stage
    print(hangman[wrong_guesses])

    # Display the hidden word
    display_word = ""

    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("Word:", display_word)

    # Check if player guessed the complete word
    if "_" not in display_word:
        print("\n Congratulations!")
        print("You guessed the word:", word)
        break

    # Take input from user
    guess = input("\nEnter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print(" Enter only one alphabet.\n")
        continue

    # Check repeated guess
    if guess in guessed_letters:
        print(" You already guessed that letter.\n")
        continue

    # Save guessed letter
    guessed_letters.append(guess)

    # Check whether guess is correct
    if guess in word:
        print(" Correct Guess!\n")
    else:
        wrong_guesses += 1
        print(" Wrong Guess!")
        print("Remaining Chances:", 6 - wrong_guesses, "\n")

# If player loses
if wrong_guesses == 6:
    print(hangman[6])
    print(" Game Over!")
    print("The correct word was:", word)
