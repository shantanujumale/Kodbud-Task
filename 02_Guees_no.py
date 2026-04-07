# Task 2: Create a Number guessing game
import random

number = random.randint(1,100)
a = 0

print("Welcome to the Number Gussing Game...!")
print("Choose the Number between 1 to 100")

while True:
    guess = int(input("Enter your guess"))
    a = a + 1

    if guess < 1 or guess > 100:
        print("Please enter number between 1 and 100.")
        continue

    if guess > number :
        print("Too High...")

    elif guess < number :
        print("Too Low...")
    
    else:
        print("Correct! You guessed the number.")
        print("Total attempts:", a)  
