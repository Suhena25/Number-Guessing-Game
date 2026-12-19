
import random

# Generate a random number between 1 and 100
secret_number = random.randint(1, 100)

# Count the number of attempts
attempts = 0

print("================================")
print("     NUMBER GUESSING GAME")
print("================================")
print("I have selected a number between 1 and 100.")
print("Try to guess the number!")

# Repeat until the user guesses correctly
while True:
    guess = int(input("\nEnter your guess: "))
    attempts += 1

    if guess > secret_number:
        print("Too High! Try again.")

    elif guess < secret_number:
        print("Too Low! Try again.")

    else:
        print("Congratulations! You guessed the correct number.")
        print("Total attempts:", attempts)
        break
