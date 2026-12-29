# nested IF statement
username = input("enter username: ")

if username == "admin":
    password = input("enter password: ")
    
    if password == "python123":
        print("login successfull")
    else:
        print("incorrect password")
        
else:
    print("username not found")
    

#using logical operators
age = int(input("enter your age: "))
has_id = input("do you have an id? (yes/no): ").lower()

if age >= 18 and has_id == "yes":
    print("you meet the condition")
else:
    print("you do not meet the condition")



# using the NOT operator

is_blocked = False

if not is_blocked:
    print("user is allowed")
else:
    print("user is blocked")
    


#using a conditional expression
age = int(input("enter your age: "))

result = "adult" if age >= 18 else "minor"

print(result)