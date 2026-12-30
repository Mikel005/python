# count the digits in a number
number = int(input("enter starting number: "))

number = abs(number)
count = 0

if number == 0:
    count = 1
else:
    while number > 0:
        number = number // 10
        count += 1
print("number of digits:", count)




#check whether a number is prime
number = int(input("enter a number:"))
is_prime = True
if number <= 1:
    is_prime = False
else:
    for i in range(2, number):
        if number % i == 0:
            is_prime = False
            break
if is_prime:
    print(number, "is a prime number")
else:
    print(number, "is not a prime number")
    
    

#Display all prime numbers within a range
start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))

print("Prime numbers:")

for number in range(start, end + 1):

    if number > 1:

        is_prime = True

        for i in range(2, number):

            if number % i == 0:

                is_prime = False
                break

        if is_prime:
            print(number)




#generating the fibonacci sequence
terms = int(input("How many Fibonacci terms? "))

first = 0
second = 1

if terms <= 0:

    print("Enter a positive number")

else:

    for i in range(terms):

        print(first, end=" ")

        next_number = first + second

        first = second

        second = next_number