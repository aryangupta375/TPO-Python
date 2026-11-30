# Code that might cause an error goes inside try
try:
    num = int(input("Enter a number: "))
    result = 100 / num
    print("The result is:", result)

# Runs if the user types text like "abc" instead of a number
except ValueError:
    print("Invalid input. Please enter a valid number.")

# Runs if the user types 0
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")

# Always runs, whether there was an error or not
finally:
    print("The final block")