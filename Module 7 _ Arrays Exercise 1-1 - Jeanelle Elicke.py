#initialize an empty array to store the numbers
numbers = []
print("Enter 20 numbers (enter 0 to stop early). ")

#loop 20 times
for i in range(20):
    num = float(input(f"Enter number {i + 1}: "))
    if num == 0: #sentinal value is entered
        break 
    numbers.append(num)

#display the numbers in reverse order that they were entered
print("\nNumbers in reverse order...")
for num in reversed(numbers):
    print(num)