#building a basic login authentication program
correct_username = "admin"
correct_password = "python123"

username = input("enter username: ")
password = input("enter password: ")

if username == correct_username and password == correct_password:
    print("login successful!")
    print("welcome to the system")
else:
    print("invalid username and password")
    print("access denied")