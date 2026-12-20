# Mini app 2: guess the number
import random

RATINGS = {1: "Lucky!", 2: "Great", 3: "Good"}


def play(secret):
    guesses = []
    while True:
        guess = int(input("Guess: "))
        if guess in guesses:
            print("You tried that one already")
            continue
        guesses.append(guess)
        if guess == secret:
            return guesses
        print("Higher" if guess < secret else "Lower")
        if abs(guess - secret) == 1:
            print("You're very close!")


secret = random.randint(1, 10)
guesses = play(secret)
print(f"You got it in {len(guesses)} guess(es)!")
print("Your guesses:", guesses)
print(RATINGS.get(len(guesses), "Keep practising"))
