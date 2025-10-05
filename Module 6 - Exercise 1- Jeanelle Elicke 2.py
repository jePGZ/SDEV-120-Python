# Program: Using OR in my python code
# Author: Jeanelle Elicke
# Date: 105/2025
# Purpose: To demostrate how OR works in a python program

'''
Example: A person can get a free entry if they are
under 5 y/o OR over 60 y/o
'''

age = int(input("Enter your age: "))

if age < 5 or age > 60:
    print("You get free entry!!!")
else:
    print("You need to by a ticket!")