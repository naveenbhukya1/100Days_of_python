import random

print("Welcome to Rock Paper Scissors!")

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

game_images = [rock, paper, scissors]

# User input
user_choice = int(input("What do you choose? Type 0 for Rock, 1 for Paper, 2 for Scissors:\n"))

# Validate input first
if user_choice < 0 or user_choice > 2:
    print("Invalid input. You lose.")
else:
    print("\nYou chose:")
    print(game_images[user_choice])

    system_generated = random.randint(0, 2)
    print("Computer chose:")
    print(game_images[system_generated])

    # Game logic
    if user_choice == system_generated:
        print("It's a draw.")
    elif (user_choice == 0 and system_generated == 2) or \
         (user_choice == 1 and system_generated == 0) or \
         (user_choice == 2 and system_generated == 1):
        print("You win!")
    else:
        print("You lose.")
