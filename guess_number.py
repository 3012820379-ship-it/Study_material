import random

secret_number = random.randint(1, 100)
guessed_maximum = 7
attempts = 0
guessed_correctly = False
for attempt in range(1, guessed_maximum + 1):
    guess = int(input("Guess the number between 1 and 100: "))

    if guess < secret_number:
        print("Too low! Try again.")

    elif guess > secret_number:
        print("Too high! Try again.")
    else:
        print(f"Congratulations! You guessed the number {secret_number} in {attempts} attempts.")
        guessed_correctly = True
        break
if not guessed_correctly:
     print(f"Out of attempts! The number was {secret_number}.")