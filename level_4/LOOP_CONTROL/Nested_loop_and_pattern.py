# print a square star parttern
for i in range(5):

    for j in range(5):

        print("*", end=" ")

    print()



# print a right angle triangle
for i in range(1, 6):

    for j in range(i):

        print("*", end=" ")

    print()


# print a number triangle
for i in range(1, 6):

    for j in range(1, i + 1):

        print(j, end=" ")

    print()



# print a multiplication table from 1 to 10
for i in range(1, 11):

    print(f"\nMultiplication table of {i}")

    for j in range(1, 11):

        print(f"{i} x {j} = {i * j}")
        



