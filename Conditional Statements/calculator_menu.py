# Show the menu
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = int(input("Enter your choice (1-4): "))
a = float(input("First number: "))
b = float(input("Second number: "))

if choice == 1:
    print("Result:", a + b)
elif choice == 2:
    print("Result:", a - b)
elif choice == 3:
    print("Result:", a * b)
elif choice == 4:
    # Dividing by zero causes an error, so check first
    if b == 0:
        print("Error: Division by zero is not allowed.")
    else:
        print("Result:", a / b)
else:
    print("Invalid choice!")