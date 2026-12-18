import random

random_number = random.randint(1, 10)
name = input("What is your name? ")
guesses_left = 3

print(f"Hello {name}, welcome to the guessing game.")
print("INSTRUCTION: You have 3 chances to guess the correct number (1–10).")

while guesses_left > 0:
    try:
        guess = int(input("Enter your guess: "))
    except ValueError:
        print("Please enter a valid whole number.")
        continue

    if guess == random_number:
        print(f"Your guess {guess} is correct! Well done, {name}!")
        break
    else:
        guesses_left -= 1
        if guesses_left > 0:
            print(f"Your guess {guess} is not correct! You have {guesses_left} guesses left.")
        else:
            print(f"Your guess {guess} is not correct and you have exhausted your chances.")
            print(f"The correct number was {random_number}.")