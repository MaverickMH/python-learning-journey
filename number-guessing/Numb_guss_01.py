import random

#Let Computer pick a number

secret_number = random.randint(1, 100)
attempts = 0
print("I am thinking of a number between 1 and 100.")

#Let user guess the number

while True:
    guess = int(input("Your guess: "))
    attempts += 1

    #Check the guess against the secret number
    
    if guess == secret_number:
        print(f"Correct! You got in {attempts} attempts.")
        break
    elif guess < secret_number:
        print("Too Low!")
    else:
        print("Too high")