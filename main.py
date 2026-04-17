import random
from hangman_words import word_list
from hangman_art import stages, logo

print(logo)

chosen_word = random.choice(word_list)
word_length = len(chosen_word)

lives = 6
game_over = False
correct_letters = []
guessed_letters = []

display = ["_"] * word_length

print("Word to guess: " + " ".join(display))

while not game_over:
    print(f"\n**************************** {lives}/6 LIVES LEFT ****************************")
    guess = input("Guess a letter: ").lower().strip()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.")
        continue

    if guess in guessed_letters:
        print(f"You already guessed '{guess}'. Try another letter.")
        continue

    guessed_letters.append(guess)

    if guess in chosen_word:
        correct_letters.append(guess)
        for index, letter in enumerate(chosen_word):
            if letter == guess:
                display[index] = letter
        print("Nice guess!")
    else:
        lives -= 1
        print(f"You guessed '{guess}'. That letter is not in the word.")

    print("Word to guess: " + " ".join(display))
    print(stages[lives])

    if "_" not in display:
        game_over = True
        print("**************************** YOU WIN ****************************")

    if lives == 0:
        game_over = True
        print("*********************** YOU LOSE **********************")
        print(f"The word was: {chosen_word}")
