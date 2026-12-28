#=====================================================
# INTERACTIVE  STUDENT MANAGEMENT SYSTEM
#=====================================================

print("================================================")
print("========== STUDENT MANAGEMENT SYSTEM ==========")
print("================================================")

#PART1: COLLECT STUDENT INFORMATION

name = input("enter student name:")
age = int(input("enter student age:"))
department = input("enter department")
university = input("enter university:")

#PART2: COLLECT EXAMINATION SCORES

print("\n======= enter examinatio scores ==========")

mathematics = float(input("mathematics:"))
english = float(input("english:"))
physics = float(input("physics:"))
chemistry = float(input("chemistry:"))
biology = float(input("biology:"))

total = (
    mathematics +
    english +
    physics +
    chemistry +
    biology
)

average = total / 5

#PART4: DISPLAY STUDENT REPORT

print("\n==========================================")
print("         student report                ")
print("============================================")


print(f"name: {name}")
print(f"age: {age}")
print(f"department: {department}")
print(f"university: {university}")

print("-------------------------------------------------")

print(f"mathematics:  {mathematics}")
print(f"english:  {english}")
print(f"physics:  {physics}")
print(f"chemistry:  {chemistry}")
print(f"biology:  {biology}")

print("-------------------------------------------------")

print(f"total score: {total}")
print(f"average sxore: {average:.2f}")

print("===========================================")
print("               report completed            ")
print("===========================================")