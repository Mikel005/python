#finding the largest of two number
number1 = int(input("enter first number"))
number2 = int(input("enter second number"))

if number1 > number2:
    print("first number is bigger")
elif number2 > number1:
    print("second number is bigger")
else:
    print("both number are equal")
    
    
#finding the largest of two number
number1 = int(input("enter first number"))
number2 = int(input("enter second number"))
number3 = int(input("enter third number"))

if number1 >= number2 and number1 >= number3:
    print("first number is bigger")
elif number2 >= number1 and number2 >= number3:
    print("second number is bigger")
else:
    print(" third number is the largest ")
    
    



#creating a grading system
score = float(input("enter your examination score: "))

if score < 0 or score > 100:
    print("invalid score")
    
elif score >= 70:
    print("grade: A")
elif score >= 60:
    print("grade: B")
elif score >= 50:
    print("grade: C")
elif score >= 45:
    print("grade: D")
elif score >= 40:
    print("grade: E")
else:
    print("grade: F")



#check whether a year is a leap year
year = int(input("enter a year: "))

if year % 400 == 0:
    print("this is a leap year")
elif year % 100 == 0:
    print("this is not a leap year")
elif year % 4 == 0:
    print("this is a leap year")
else:
    print("this is not a leap year")
