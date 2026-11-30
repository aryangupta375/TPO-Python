a = int(input("Enter first number: "))
b = int(input("Enter second number: "))


# Each function takes two numbers and returns the answer
def add(x, y):
    return x + y


def sub(x, y):
    return x - y


def mul(x, y):
    return x * y


def div(x, y):
    # Avoid dividing by zero
    if y == 0:
        return "Error: Division by zero is not allowed."
    return x / y


print("Sum:", add(a, b))
print("Subtraction:", sub(a, b))
print("Multiplication:", mul(a, b))
print("Division:", div(a, b))