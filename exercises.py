# Write a dice rolling game program
# Write a python program that keeps asking the user if they want to roll the dice,
# It should ask them to choose a yes/no or y/n as answer
# If the user inputs 'yes' or 'y', generate 2 random dice numbers,
# If the user enters another value rather than 'yes' or 'y' or 'no' or 'n',
# tell them 'Invalid choice!' and continue the game
# If the user inputs 'no' or 'n', tell them 'Thanks for playing!', then terminate the game.

# Solution:
# 1.) Ask the user if they want to roll the dice
# 2.) If user enters 'yes',:
#       generate 2 random dice numbers
# print those numbers
# 3.) If the user enters 'no':
# print Gerrout and end game
# 4.) Else:
# Print invalid choice and input a valid choice
# and continue with the game


# CODE
import random

user_input = input("Do you want to roll the dice? (yes/no): ").lower().strip()
while True:
    if user_input == 'yes':
        dice1 = random.randint(1, 6)
        dice2 = random.randint(1, 6)
        print(f"You rolled a {dice1} and a {dice2}.")
        user_input = input("Do you want to roll the dice again? (yes/no): ")
    elif user_input == 'no':
        print("Thanks for playing!")
        break
    else:
        print("Invalid choice!")
