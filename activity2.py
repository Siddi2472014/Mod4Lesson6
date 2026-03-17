import random
print("Welcome to the guess the number game!I am thinking of a number from 1 to 100.You've got 6 attempts to guess the number!")
computer_num=random.randint(1,100)
attempts=0
while attempts<6:
    user_guess=int(input("What is your guess?"))
    attempts += 1
    if user_guess<computer_num:
        print("Too low! Try again.")
    elif user_guess>computer_num:
        print("Too high! Try again.")
    else:
        print("Congratulations! You guessed the number!")
        break

    if attempts == 6 and user_guess != computer_num:
        print(f"Sorry, you've run out of attempts. The number was {computer_num}.")