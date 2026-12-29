# using multiple condition to determine whether a transaction can proceed

balance = 50000

print("============ ATM withdrawal ==============")

amount = float(input("enter withdrawal amount"))

if amount <= 0:
    print("invalid withdrawal amount")
elif amount > balance:
    print("insufficient funds")
elif amount % 100 != 0:
    print("enter an amount in multiples of 100")
else:
    balance = balance - amount
    print("withdrawal successful")
    print("amount withdrawn: #", amount)
    print("remaining balance: #", balance)
    

