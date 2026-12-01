# A class is a blueprint. Here, the blueprint is for a Calculator.
class Calculator:

    # __init__ runs automatically when a new Calculator is created.
    # It stores the two numbers.
    def __init__(self, a, b):
        self.a = a
        self.b = b

    # Method to add the two numbers
    def add(self):
        self.result = self.a + self.b
        return self.result

    # Method to subtract the second number from the first
    def subtract(self):
        self.result = self.a - self.b
        return self.result

    # Method to multiply the two numbers
    def multiply(self):
        self.result = self.a * self.b
        return self.result

    # Method to divide the first number by the second
    def division(self):
        # Dividing by zero causes an error, so check first
        if self.b == 0:
            return "Error: Division by zero is not allowed."
        self.result = self.a / self.b
        return self.result


# Take two numbers from the user
a = int(input("Enter First No.: "))
b = int(input("Enter Second No.: "))

# Create an object (a real Calculator) from the blueprint
calc = Calculator(a, b)

# Call each method using a dot and brackets
print("Addition:", calc.add())
print("Subtraction:", calc.subtract())
print("Multiplication:", calc.multiply())
print("Division:", calc.division())