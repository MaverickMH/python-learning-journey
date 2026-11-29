import random

#Let Computer guess the number

secret_number = random.randint(1, 200)
attempts = 0
print("I am thinking of a number between 1 and 200")

#Let user guess the number

while True:
    try:
        guess = int(input("Your guess: "))
    except ValueError:
        print("Please enter a whole number")
        continue
    attempts += 1

    #Check the guess against the secret number
    if guess == secret_number:
        print(f"Congratulation! You guessed the number in {attempts} attempts")
        break
    elif guess < secret_number:
        print("Too Low")
    else:
        print("Too high")