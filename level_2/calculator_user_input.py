# ask for student score

print("========== student score =========")

score1 = float(input("enter first score: "))
score2 = float(input("enter second score: "))
score3 = float(input("enter third score: "))
score4 = float(input("enter fourth score: "))
score5 = float(input("enter fifth score: "))

total = score1 + score2 + score3 + score4 + score5

print("\nTotal score:", total)
print ("I'm the best")
print("i can di this")

# calculate the average score
print("========== student average ===========")

score1 = float(input("enter math score:"))
score2 = float(input("enter physics score:"))
score3 = float(input("enter english score:"))
score4 = float(input("enter chemistry score:"))
score5 = float(input("enter biology score:"))

total = score1 + score2 + score3 + score4 + score5

average = total / 5

print("\ntotal score:", total)
print("average score:", average)


# create a currency conversion program

print("===== USD to naira converter =======")

#example exchange rate: update it when  necessary.
exchange_rate = 1500

dollars = float(input("enter amount in USD :"))

naira = dollars * exchange_rate

print("\ndollar amount: $", dollars)
print("naira amount:", naira)


#build a shopping receipt
print("======= shopping receipt ========")

product1 = float(input("enter price of product 1:"))
product2 = float(input("enter price of product 2:"))
product3 = float(input("enter price of product 3:"))

total = product1 + product2 + product3

print("\n======RECEIPT=======")

print("product 1: #", product1)
print("product 2: #", product2)
print("product 3: #", product3)

print("--------------------------------")
print("total: #", total)



#calculating electric bill
print("=========elecric bill calculator==========")

customer_name = input("enter customer name: ")

units = float(input("enter electric unit consumed"))

tariff = 100

bill = units * tariff

print("\n======= eletricity bill ===========")

print("customer:", customer_name)
print("units consumed:", units)
print("cost per unit: #", tariff)
print("total eletricity bill:#", bill)
