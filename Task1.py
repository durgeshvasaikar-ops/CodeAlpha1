# TASK 1: Simple Hangman Game

import random

# 1. Predefined word list (5 words only)
words = ["python", "java", "django", "html", "robot"]

# 2. Select random word
secret_word = random.choice(words)

# 3. Game variables
guessed_letters = []
wrong_guesses = 0
max_wrong = 6

print("🎮 Welcome to Hangman Game!")
print("Guess the word one letter at a time.")

# 4. Game loop
while wrong_guesses < max_wrong:
    # Display current progress
    display_word = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
    print("\nWord:", display_word.strip())

    # Check win condition
    if all(letter in guessed_letters for letter in secret_word):
        print("🎉 Congratulations! You guessed the word:", secret_word)
        break

    # Take user input
    guess = input("Enter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("⚠️ Please enter a single valid letter.")
        continue

    if guess in guessed_letters:
        print("⚠️ You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Check guess
    if guess in secret_word:
        print("✅ Correct guess!")
    else:
        wrong_guesses += 1
        print("❌ Wrong guess! Remaining attempts:", max_wrong - wrong_guesses)

# 5. Lose condition
if wrong_guesses == max_wrong:
    print("\n💀 Game Over! The word was:", secret_word)
