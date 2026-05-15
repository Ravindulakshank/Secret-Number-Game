import random
secret_number = random.randint(1,10)
user_guess = 0

print("Welcome to Secret Number Game..!")

while user_guess != secret_number:
    user_guess = int(input("Guess a number between 1 and 10: "))

    if user_guess < secret_number:
        print("Too low! Try again.")
    elif user_guess > secret_number:
        print("Too high! Try again.")
    else:
        print("Congratulations! You won!")