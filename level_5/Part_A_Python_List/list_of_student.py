# creating a list of student
students = ["michael","john","David","james","peter"]

#display the list
print(students)

#accessing element in a list
students = ["Michael", "John", "David", "James", "Peter"]

print(students[0])
print(students[1])
print(students[2])
print(students[3])
print(students[4])


#you can also use nagetive index
students = ["Michael", "John", "David", "James", "Peter"]

print(students[-1])
print(students[-2])


#add element to a list
# python provides append(), isert(), and extend()
students = ["Michael", "John", "David"]

# Add one student to the end

students.append("James")

# Insert a student at index 1

students.insert(1, "Peter")

# Add multiple students

students.extend(["Mary", "Grace"])

print(students)




# Remove elements from a list 
students = ["Michael", "John", "David", "James", "Peter"]

# Remove by value

students.remove("John")

# Remove by index

students.pop(1)

# Delete an element using del

del students[0]

print(students)




#you can also clear the entire list
students = ["Michael", "John", "David"]

students.clear()

print(students)




# Sort a list
numbers = [50, 10, 80, 20, 40, 30]

# Sort in ascending order

numbers.sort()

print(numbers)

# Sort in descending order

numbers.sort(reverse=True)

print(numbers)

#you can also sort names alphabetically
names = ["Peter", "Michael", "David", "James"]

names.sort()

print(names)




#find the largest element in a list
numbers = [20, 50, 10, 90, 30, 70]

largest = max(numbers)

print("Largest number:", largest)


# Try solving it yourself using a loop 
numbers = [20, 50, 10, 90, 30, 70]

largest = numbers[0]

for number in numbers:

    if number > largest:
        largest = number

print("Largest number:", largest)