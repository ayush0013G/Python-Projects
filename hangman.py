import random

words = ["python", "apple", "computer", "mobile", "coding"]

word = random.choice(words)

guessed_word = ["_"] * len(word)
incorrect_guesses = 0
max_attempts = 6
guessed_letters = []

print("Welcome to Hangman Game!")

while incorrect_guesses < max_attempts and "_" in guessed_word:

    print("\nWord:", " ".join(guessed_word))
    print("Wrong guesses:", incorrect_guesses)

    guess = input("Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Enter only one letter!")
        continue

    if guess in guessed_letters:
        print("Already guessed!")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("Correct guess!")

        for i in range(len(word)):
            if word[i] == guess:
                guessed_word[i] = guess
    else:
        print("Wrong guess!")
        incorrect_guesses += 1

if "_" not in guessed_word:
    print("\nCongratulations! You won!")
else:
    print("\nGame Over!")

print("The word was:", word)
