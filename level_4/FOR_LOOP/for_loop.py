# print number from one to hundred
for number in range(1, 101):
    print(number)
    

#print even number from 1 to 100
for number in range(1, 100):
    if number % 2 == 0:
        print (number)


#print odd numbers from 1 to 100

for number in range(1, 100):
    if number % 2 != 0:
        print(number)
#for a shorter method
for number in range(1, 100, 2):
    print(number)



#print multiplication  table
number = int(input("enter a number: "))

print(f"\nMultiplication table of {number}")

for i in range(1, 13):
    result = number * i
    print(f"{number} * {i} = {result}")


#calculate the sum of numbers from 1 to 100
total = 0
for number in range(1, 100):
    total = total + number
    print("total:", total)


#calculate factorial of a number
number = int(input("enter a number:"))

factorial = 1
if number < 0:
    print("factorial is not defined for negative numbers")
else:
    for i in range(1, number + 1 ):
        factorial *= i
    print("factorial:", factorial)


#reverse a number
number = int(input("enter a number:"))

reverse = 0

while number > 0:
    digit = number % 10
    reverse = reverse * 10 + digit
    number = number // 10
    
    print("revered numbee: ", reverse)