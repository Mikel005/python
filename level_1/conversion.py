age = 22
age_string = str(age)

print(age_string)
print(type(age_string))


# convert string to interger
num = "100"
num1 = 710.34

con_num = int(num)
con_num1 = int(num1)

print(con_num)
print(type(con_num))

print(con_num1)
print(type(con_num1))

# python operator

a = 20
b = 6

print("addition", a + b)
print("subtraction", a - b)
print("multiplication", a * b)
print("division", a / b)
print("floor division", a // b)
print("remainder", a % b)
print("power", a ** b)

# useing comparison
a =20
b =10

print(a == b)
print(a != b)
print(a > b)
print(a < b)
print(a >= b)
print(a <= b)

# using logical operator

#and  both condition must be true
#or   atleast one condition must be true
#not  reverses a boolean value

age = 22
has_id = True

#AND operator

print(age >= 18 and has_id == True)

#OR operator

print(age >= 18 or has_id == False)

#NOT operator

print(not has_id)


#using assigngment operator
#it allows us to update variables

num = 10

num += 5
print(num) # 10 + 5

num -= 3
print(num) # 15 - 3

num *= 2
print(num) # 12 * 2

num /= 4
print(num) # 24 / 4

num **= 2
print(num) # 6 ** 2

