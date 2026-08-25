import random
print("🎲 Welcome to the Number Guessing Game!\n")

secret_number = random.randint(1,10)
attempts = 0
while True:
    try:
        gussed_number = int(input("Guess a number between 1 and 10: "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        continue
    attempts += 1
    #guss == secret number
    if gussed_number == secret_number:
        print(f"You guessed the number in {attempts} attempts!")
        break
    #guss < secret number
    elif gussed_number < secret_number:
        print("Too low! Try again.")
    #guss > secret number
    elif gussed_number > secret_number:
        print("Too high! Try again.")


