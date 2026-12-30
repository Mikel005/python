correct_password = "python123"

attempts = 3

while attempts > 0:

    password = input("Enter password: ")

    if password == correct_password:

        print("Access granted!")

        break

    else:

        attempts -= 1

        print("Incorrect password")

        print("Attempts remaining:", attempts)

if attempts == 0:

    print("Access blocked!")