import random

while True:
    choice = input(
        "Welcome to the Number Guessing Game!\n Type [yes/no] to play... \n").lower()
    if choice == "yes":
        print("Guess a number between 1 and 3...\n")
        number = int(random.randint(1, 3))
        guess = int(input("Enter your guess: "))
        if guess < number:
            print(
                f"It's too low!\n")
        elif guess > number:
            print(
                f"It's too high!\n")
        if guess == number:
            print(
                f"Congratulations! You guessed the correct number {number}!\n")

        else:
            print(
                f"Sorry, the correct number was {number}. Better luck next time!\n")
        break
    elif choice == "no":
        print("Thank you for playing! \n")
        break
    else:
        print("Invalid input. Please type [yes/no] to play the game.")
