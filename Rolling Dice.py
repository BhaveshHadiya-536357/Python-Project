import random


while True:
    choice = input(
        "Welcome to the Dice Rolling Game!\n Type [yes/no] to play... \n").lower()
    if choice == "yes":
        print("Rolling the dice...\n")
        number = int(random.randint(1, 6))
        print(f"You rolled a {number}!\n")
        break
    elif choice == "no":
        print("Thank you for playing! \n")
        break
    else:
        print("Invalid input. Please type [yes/no] to roll the dice.")
