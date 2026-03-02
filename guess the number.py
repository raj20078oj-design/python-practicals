import random

num = random.randint(1, 50)
guess = 0

while guess != num:
    guess = int(input("Guess number (1-50): "))
    if guess > num:
        print("Too high")
    elif guess < num:
        print("Too low")
    else:
        print("Correct! You guessed it.")
