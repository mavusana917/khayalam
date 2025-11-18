
import random

def number_guessing_game():
    # Generate a random number between 0 and 10
    number_to_guess = random.randint(0, 10)

    # Get user's guess
    try:
        user_guess = int(input("Guess a number between 0 and 10: "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        return

    # Check if the guess is correct
    if user_guess == number_to_guess:
        print("Congratulations! You guessed the number correctly.")
    else:
        print(f"Sorry, the correct number was {number_to_guess}.")

number_guessing_game()
