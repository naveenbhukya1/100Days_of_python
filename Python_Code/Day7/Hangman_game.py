# Hangman game for guessing the word

import random
stages = [
    """
     ------
     |    |
          |
          |
          |
          |
    =========
    """,
    """
     ------
     |    |
     O    |
          |
          |
          |
    =========
    """,
    """
     ------
     |    |
     O    |
     |    |
          |
          |
    =========
    """,
    """
     ------
     |    |
     O    |
    /|    |
          |
          |
    =========
    """,
    """
     ------
     |    |
     O    |
    /|\\   |
          |
          |
    =========
    """,
    """
     ------
     |    |
     O    |
    /|\\   |
    /     |
          |
    =========
    """,
    """
     ------
     |    |
     O    |
    /|\\   |
    / \\   |
          |
    =========
    """
]


# storing a list word in list
words = ["apple","banana","cherry","avocado","guava"]

lives = 6
chosen_word = random.choice(words)
print(chosen_word)

placeholder = ""
word_length = len(chosen_word)

for positions in range(word_length):
    placeholder += "_"
print(placeholder)

game_over = False
correct_letters = []

while not game_over:

    # user guessed word
    guessed_word = input("Guess a letter: ").lower()

    # comparing guessed_word and  choosen word
    display = ""


    for letters in chosen_word:
        if letters == guessed_word:
            display += letters
            correct_letters.append(guessed_word)

        elif letters in correct_letters:
            display += letters
        else:
            display += "_"
    print(display)

    if guessed_word not in chosen_word:
        lives -= 1
        if lives == 0:
            game_over = True
            print("You Lose.")

    if "_" not in display:
        game_over = True
        print("You win ")

    print(stages[lives])
