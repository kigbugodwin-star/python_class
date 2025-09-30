# LOOPS
# FOR LOOP
# fruits = ["apple", "banana", "cherry", "mango", "orange"]
# for fruit in fruits:
#     print(fruit)


# name = "Godwin"
# for G in name:
#     print(G)

# for fruit in fruits:
#     if fruit == "banana":
#         print("Yes, banana is present")
#     else:
#         print("No, banana is not present")


# for banana in fruits:
#     if banana == "banana":
#         print("Yes, banana is present")
#         break
# if fruits == "banana":
#     print("Yes, banana is present")
# else:
#     print("No, banana is not present")


# # WHILE LOOP
# age = 0
# while age < 18:
#     print("You are still young")
#     age += 1
# else:
#     print("You are not young")

# age = 5
# while age < 10:
#     print("You are still young")
#     age += 1
# else:
#     print("You are not young")

# first_array = [1, 5, 3, 0, 5]
# second_array = [6, 5, 1, 9, 10]

# sorted_array = sorted(first_array + second_array)
# print(sorted_array)

# sorted_array = sorted(first_array)
# sorted_array.extend(sorted(second_array))
# sorted(first_array).extend(sorted(second_array))
# print(sorted_array)

# SET IN PYTHON
# a = {1, 2, 3, 4, 5}
# b = {4, 5, 6, 7, 8}
# print(a)
# print(b)
# print('a union b', a | b)
# print('a intersection b', a & b)
# print('a difference b', a - b)
# print('b difference a', b - a)

# # DICTIONARIES IN PYTHON
# person = {
#     'name': 'Test Name',
#     'hobbies': ['reading', 'swimming', 'travelling'],
#     'age': 30,
#     'city': 'Lagos',
#     'gender': 'male',
#     'interesrs': ['pop', 'rock', 'jazz'],

# }

# print(person['name'])
# print(person['hobbies'])
# print(person['age'])
# print(person['city'])
# print(person)

# for key, value in person.items():
#     print(f'{key}: {value}')

# for key in person:
#     value = person[key]
#     print(f'{key}: {value}')


#
# FUNCTION IN PYHTON

# import small_math


# def greet():
#     print("Hello")

#     greet()


# def add(a, b):
#     return a+b

#     print(add(2, 3))


# def name_function(name="John"):
#     return name

#     print(name_function(name="John"))

#     # create a function that would take a number as a parameter and return the square of that number
# small_math.square(3)
# print(small_math.square(3))


# def square 3


# from small_math import square

# result = square(10)
# print(result)


# RUNNING SUM

# number = [1, 2, 3, 4, 5, 6, 7, 8, 9]
# total = 0
# for num in number:
#     total += num
#     print(total)

# def greeting():
#     print('Hello, Godwin Kigbu')


# greeting()

# def greeting(first_name, last_name, age=37):
#     print('Hello, My name is ', first_name,
#           last_name, ".i'm", age, "years old")
#     # print(f"Welcome back, {first_name} {last_name}")
#     print(f"Hello, My name is {first_name} {last_name}. i'm {age} years old")


# greeting('Godwin', 'Kigbu')
# greeting('Godwin', 'Kigbu', 37)

# def sun_two_numbers(num1, num2):
#     return [num1 + num2]


# result = sun_two_numbers(5, 10)
# print(result)

# def sum_two_numbers(num1=10, num2=10):
#     result = num1 + num2
#     print(result)

#     return num1 + num2


# print(sum_two_numbers(5, 15))

# def user_grade(grade1, grade2):
#     return (grade1 + grade2) / 2


# Godwin = user_grade(10, 100)
# if (Godwin) > 60:
#     print('Pass')
# elif Godwin > 50:
#     print('Just dey gp')
# else:
#     print('Repeat for me jor')


# def user_grade2(grade1, grade2):
#     result = (grade1 + grade2) / 2

#     if (result) > 60:
#         print('Pass')
#     elif result > 50:
#         print('Just dey gp')
#     else:
#         print('Repeat for me jor')


# user_grade2(10, 100)

# ----- LIST COMPREHENSION -----
# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# for num in numbers:
#     print(num * 2)


# salaries = [200000, 100000, 300000]
# increment = []
# for salary in salaries:
#     new_salary = salary + (salary * 0.25)
#     increment.append(new_salary)

# ----- LIST COMPREHENSION -----
# APPROACH USING LIST COMPREHENSION
# values = [10, 20, 30]
# new_values = [value * 2 for value in values]
# print(new_values)

# # MANUAL APPROACH
# Values = [10, 20, 30]
# new_values = []
# for value in values:
#     result = value * 2
#     new_values.append(result)

# print(new_values)


# ----- BUILT IN MODULES AND LIBRARIES -----
# Math (Mathematics operation)
# import math

# print(math.sqrt(81))
# print(math.pi(81)
# print(math.factorial(5))
# print(math.cos(90))


# Random (random numbers)
# import random
# print(random.randint(1, 10))

# fruits = ["apple", "banana", "cherry", "mango", "orange"]
# print(random.choice(fruits))


# datetime (date and time)
# import datetime
# datetime.datetime.now()

# from datetime import datetime
# print(datetime.now())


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

user_input = input("Do you want to roll the dice? (yes/no): ")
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
