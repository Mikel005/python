# build a guessing game
import random

secret_number = random.randint(1, 100)

attempts = 0

print("===== NUMBER GUESSING GAME =====")

while True:

    guess = int(input("Guess a number between 1 and 100: "))

    attempts += 1

    if guess == secret_number:

        print("Congratulations! You guessed correctly.")

        print("Attempts:", attempts)

        break

    elif guess < secret_number:

        print("Too low! Try again.")

    else:

        print("Too high! Try again.")





#calculate t he sum of digits
number = int(input("Enter a number: "))

number = abs(number)

total = 0

while number > 0:

    digit = number % 10

    total += digit

    number //= 10

print("Sum of digits:", total)






#check whether a number is palindrome
number = int(input("Enter a number: "))

original = number

reverse = 0

if number < 0:

    print("Negative numbers are not palindromes in this exercise")

else:

    while number > 0:

        digit = number % 10

        reverse = reverse * 10 + digit

        number //= 10

    if original == reverse:

        print("Palindrome number")

    else:

        print("Not a palindrome")
        





