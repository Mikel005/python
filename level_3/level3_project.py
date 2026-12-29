#======================================================
# INTERACTIVE ATM BANKING SYSTEM
#======================================================

# Account information
correct_pin = "123"
balance = 100000

print("==============================================")
print("           wlcome to ATM                ")
print("==============================================")

#part 1:
pin = input("enter your ATM pin: ")

if  pin == correct_pin:
    print("\nLogin successfull!")
    
    print("\n======= ATM ==========")
    print("1. check balance")
    print("2. withdraw money")
    print("3. deposit money")
    print("4. exit")
    
#part 2:
    choice = input("\nselect an option: ")

#check balance
    if choice == "1":
        print("\nyour account balance is: #",balance)
#withdrawal
    elif choice == "2":
        amount = float(input("enter withdrawal amount: #"))
        if amount <= 0:
                print("invalid amount")
        elif amount > balance:
                print("insufficient funds")
        else:
                balance = balance - amount
                print("withdrawal successfull")
                print("withdrawn: #",amount)
                print("new balance: #",balance)

#deposit money
    elif choice == "3":
        amount = float(input("enter deposit amount: #"))
        if amount <= 0:
            print("invalid deposit amount")
        else:
            balance = balance + amount
            print("deposit successfull!")
            print("deposited: #",amount)
            print("new balance: #", balance)

#Exit
    elif choice == "4":
        print("thank you for banking with us!")
    else:
        print("invalid option")
            
else:
    print("\nIncorrect PIN")
    print("Access denied")
    
print("\n========== TRANSACTION COMPLETED =============")