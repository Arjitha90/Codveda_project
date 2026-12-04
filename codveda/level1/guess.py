
import random

def number_guessing_game():

    print("================================")
    print("     NUMBER GUESSING GAME")
    print("================================")

    # Generate a random number between 1 and 100
    secret_number = random.randint(1, 100)

    max_attempts = 7
    attempts = 0

    print("\nI have selected a number between 1 and 100.")
    print("You have 7 attempts to guess it!")

    while attempts < max_attempts:

        try:
            guess = int(input("\nEnter your guess: "))

            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100.")
                continue

            attempts += 1

            if guess == secret_number:
                print("\nCongratulations! You guessed correctly!")
                print("Number of attempts:", attempts)
                return

            elif guess < secret_number:
                print("Too low! Try a higher number.")

            else:
                print("Too high! Try a lower number.")

            print("Attempts remaining:", max_attempts - attempts)

        except ValueError:
            print("Invalid input! Please enter an integer.")

    print("\nGame Over!")
    print("The correct number was:", secret_number)


# Start the game
number_guessing_game()
