import random
import sys

# Predefined list of words
WORDS = ["apple", "banana", "cherry", "mango", "orange"]

# Choose a random word
word = random.choice(WORDS).lower()
guessed_letters = set()
attempts_left = 6

def display_state():
    current = " ".join(letter if letter in guessed_letters else "_" for letter in word)
    print("\nWord: ", current)
    print("Guessed letters:", " ".join(sorted(guessed_letters)) if guessed_letters else "(none)")
    print("Attempts left:", attempts_left)

print(" Welcome to Hangman!")
print("Guess the word, one letter at a time.")
display_state()

# Main game loop
try:
    while attempts_left > 0:
        guess = input("\nEnter a letter (or guess the whole word): ").strip().lower()

        # Validate input
        if not guess:
            print("Input was empty — please type a letter or a word.")
            continue

        if not guess.isalpha():
            print("Please enter only alphabetic characters.")
            continue

        # Whole-word guess
        if len(guess) > 1:
            if guess == word:
                print(f"\n Congratulations! You guessed the word: {word}")
                break
            else:
                attempts_left -= 1
                print(f" Wrong word guess! Attempts left: {attempts_left}")
                display_state()
                continue

        # Single-letter guess
        letter = guess
        if letter in guessed_letters:
            print("You already guessed that letter. Try a different one.")
            display_state()
            continue

        guessed_letters.add(letter)

        if letter in word:
            print(" Correct guess!")
        else:
            attempts_left -= 1
            print(f" Wrong guess! Attempts left: {attempts_left}")

        display_state()

        # Check if the player has guessed all letters
        if all(l in guessed_letters for l in word):
            print(f"\n Congratulations! You guessed the word: {word}")
            break
    else:
        print(f"\n Out of attempts! The word was: {word}")

except (EOFError, KeyboardInterrupt):
    # Graceful exit if user presses Ctrl+D / Ctrl+C
    print("\n\nExiting game. Goodbye!")
    sys.exit(0)
