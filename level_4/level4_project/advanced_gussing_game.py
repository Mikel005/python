# advanced number guessing game
# ==========================================
# ADVANCED NUMBER GUESSING GAME
# ==========================================

import random

print("================================")
print("      NUMBER GUESSING GAME")
print("================================")

# Game settings

minimum = 1
maximum = 100

secret_number = random.randint(minimum, maximum)

maximum_attempts = 7

attempts = 0

score = 100

print("\nGuess a number between 1 and 100.")

print("You have 7 attempts.")

# GAME LOOP

while attempts < maximum_attempts:

    guess = int(input("\nEnter your guess: "))

    attempts += 1

    if guess == secret_number:

        print("\nCongratulations!")

        print("You guessed the correct number.")

        print("Attempts used:", attempts)

        print("Your score:", score)

        break

    elif guess < secret_number:

        print("Too low! Try a higher number.")

    else:

        print("Too high! Try a lower number.")

    score -= 10

    print("Attempts remaining:", maximum_attempts - attempts)

# GAME OVER

if attempts == maximum_attempts and guess != secret_number:

    print("\nGAME OVER!")

    print("The correct number was:", secret_number)

    print("Your final score:", max(score, 0))

print("\nThank you for playing!")