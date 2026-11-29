import random

#Game Title
def number_guessing_game():
    print("=" *40)
    print("  Welcome to the Number Guessing Game!")
    print("=" *40)

    #Let Computer guess the number

    secrect_number = random.randint(1, 200)
    print("I am thinking of a number between 1 to 200.")
    attempts = 0

    #Let user choose the number

    while True:
        try:
            guess = int(input("Your guess: "))
        except ValueError:
            print("Please input a whole number.")
            continue
        attempts += 1

        if guess == secrect_number:
            print(f"Congratulation! you guessed the secret number in {attempts} attempts")
            break
        elif guess < secrect_number:
            print("Too Low")
        else:
            print("Too High")

def main():
    while True:
        number_guessing_game()
        again = input("\nYou want to play again? (y/n)").strip().lower()
        if again != "y":
            print("Goodbye!")
            break

if __name__ == "__main__":
    main()