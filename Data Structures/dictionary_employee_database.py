employee = {
    "E_ID": 101,
    "E_Name": "John",
    "Department": "IT",
    "Salary": 50000,
    "Experience": 5
}
print(employee)

# Add a new key-value pair
employee["Year of Joining"] = 2025
print(employee)

# Access one value using its key
print("Department:", employee["Department"])

print("Keys:", employee.keys())
print("Values:", employee.values())