# Q1: Student Dictionary 
student = {
    "Name": "Rahul",
    "Age": 20,
    "Branch": "Computer Engineering"
}

# i) Display the complete dictionary
print("Student Details:", student)

# ii) Display age using key "Age"
print("Student Age:", student["Age"])


# Q2: Products Dictionary 
products = {
    "Laptop": 50000,
    "Mouse": 500,
    "Keyboard": 1000
}

# i) Display price of Mouse
print("Price of Mouse:", products["Mouse"])

# ii) Update price of Keyboard to 1200
products["Keyboard"] = 1200
print("Updated Products:", products)


# Q3: calculate_grade()
def calculate_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 50:
        return "C"
    else:
        return "F"

marks = int(input("Enter marks: "))
print("Grade:", calculate_grade(marks))


# Q4: reverse_number()
def reverse_number(num):
    rev = 0
    while num > 0:
        digit = num % 10
        rev = rev * 10 + digit
        num = num // 10
    return rev

n = int(input("Enter a number: "))
print("Reversed number:", reverse_number(n))