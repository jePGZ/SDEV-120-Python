# Program: Using AND in my python program
# Author: Jeanelle Elicke
# Date: 10/5/2025
# Purpose: To demostrate how AND works in a python program

# Example: Aperson can only watch PG-13 movies if they are 13 y/o AND have a ticket

age = int(input("Enter your age: "))
has_ticket = input("Do you have a ticket? (yes/no)").lower() == "yes"

if age >= 13 and has_ticket:
    print("You can watch this movie!!!")
else: 
    print("You cannot watch this movie. You did not suffice the requirements.")