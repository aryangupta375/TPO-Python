# A dictionary stores data as key : value pairs
student = {
    "Roll No": 101,
    "Name": "John",
    "Std": 10,
    "Marks": 85
}

# Change the value of an existing key
student["Marks"] = 100
print(student)

# Access a value using its key
roll = student["Roll No"]
print("Roll No:", roll)

# get() also reads a value, but gives None if the key is missing
roll_no = student.get("Roll No")
print("Using get, Roll No:", roll_no)

# Add a new key and value
student["School"] = "ABC School"
print(student)

# keys() gives all keys
print("Keys:", student.keys())

# values() gives all values
print("Values:", student.values())

# Print keys one by one
print("Each key:")
for key in student.keys():
    print(key)

# Print values one by one
print("Each value:")
for value in student.values():
    print(value)