# check whether a number is positive or negative
number = int(input("enter a number:"))

if number > 0:
    print("the number is positive")
    
if number < 0:
    print("the number is negative")
    


#check whether a number is positive, negative or zero
number = int(input("enter a number: "))

if number > 0:
    print("postive number")
elif number < 0:
    print("negative number")
else:
    print("the number is zero")
    
    
# check whether a number is even or odd
number = int(input("enter a number: "))

if number % 2 == 0:
    print("this is an even number")
else:
    print("this is an odd number")
    
    
    
#check whether someone is eligible to vote
age = int(input("enter your age: "))

if age >= 18:
    print("you are eligible to vote")
else:
    print("you are not eligible to vote")
    
