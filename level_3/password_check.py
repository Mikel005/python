#password check
saved_password = "michael2026"

password = input("enter your password: ")

if password == saved_password:
    print("correct password")
    print("access granted")
    
else:
    print("incorrect pasword")
    print("access denied")