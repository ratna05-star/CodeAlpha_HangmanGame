import random

words = ["apple", "tiger", "chair", "pizza", "robot"]

word = random.choice(words)

guessed_letters = []

wrong_guesses = 6

print("=================================")
print("         HANGMAN GAME")
print("=================================")

while wrong_guesses > 0:

    display_word = ""

    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    if "_" not in display_word:
        print("\nCongratulations! You guessed the word.")
        break

    guess = input("Enter a letter: ").lower()

    if guess in word:
        print("Correct Guess!")
        guessed_letters.append(guess)

    else:
        wrong_guesses -= 1
        print("Wrong Guess!")
        print("Remaining chances:", wrong_guesses)

if wrong_guesses == 0:
    print("\nGame Over!")
    print("The word was:", word)