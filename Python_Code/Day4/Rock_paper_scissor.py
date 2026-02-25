import random

print("Welcome to Rock paper scissor game.")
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

# Acessing the images using list
game_images = [rock, paper, scissors]

# choose by user
user_choice = int(input("what do you choose?. Type 0 for Rock, 1 for Paper, 2 for Scissors\n"))

# debugging process
print("user has choose:")
if user_choice >= 0 and user_choice <= 2:
    print(game_images[user_choice])

# System choice
system_generated = random.randint(0,2)
print("computer generated:")
print(game_images[system_generated])

if user_choice == 0 and system_generated == 2:
    print("You Win!.")
elif system_generated == 0 and user_choice == 2:
    print("You lose.")
elif user_choice >= 3 or user_choice < 0:
    print("You typed an invalid input, You lose.")
elif system_generated > user_choice:
    print("You lose.")
elif user_choice == system_generated:
    print("It\'s Draw.")
