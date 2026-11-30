students = ["John", "Alice", "Bob", "Eve"]

print("Before adding Ram")
print(students)

# append() adds an item at the end
students.append("Ram")
print("After adding Ram")
print(students)

# remove() deletes an item by its value
students.remove("Ram")
print("After removing Ram")
print(students)

# del deletes an item by its index (1 is "Alice")
del students[1]
print("After deleting Alice")
print(students)

# Print each student one by one
print("Students one by one:")
for student in students:
    print(student)