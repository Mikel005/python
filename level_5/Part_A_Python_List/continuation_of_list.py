# find the smallest element in a list
numbers = [20, 50, 10, 90, 30, 70]

smallest = min(numbers)

print("Smallest number:", smallest)




# calculate the average of a list
scores = [80, 75, 90, 65, 85]

total = sum(scores)

average = total / len(scores)

print("Total:", total)
print("Average:", average)


#remove duplicate element
numbers = [10, 20, 30, 10, 40, 20, 50, 30]

unique_numbers = list(set(numbers))
print(unique_numbers)

#The result contains only unique numbers, but their order is not guaranted.
# To preserve the original order

numbers = [10, 20, 30, 10, 40, 20, 50, 30]

unique_numbers = list(dict.fromkeys(numbers))

print(unique_numbers)


#REVERSE A LIST
students = ["Michael", "John", "David", "James"]

students.reverse()

print(students)

#ANOTHER METHOD
students = ["Michael", "John", "David", "James"]

reversed_students = students[::-1]

print(reversed_students)




#SEARCH FOR AN ELEMENT IN A LIST
students = ["Michael", "John", "David", "James"]

search_name = input("Enter student name: ")

if search_name in students:

    print("Student found!")

else:

    print("Student not found!")