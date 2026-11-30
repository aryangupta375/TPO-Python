# pi is just a number stored in a variable (approximate value)
pi = 3.14


# A class is a blueprint. Here, the blueprint is for a Circle.
class Circle:

    # __init__ runs automatically when a new Circle is created.
    # It stores the radius given to it.
    def __init__(self, radius):
        self.radius = radius

    # Method to calculate area: pi * radius * radius
    def calcArea(self):
        return pi * self.radius * self.radius

    # Method to calculate circumference: 2 * pi * radius
    def calcCircumference(self):
        return 2 * pi * self.radius


# Take the radius from the user (float allows decimals like 2.5)
radius = float(input("Enter Radius: "))

# Create an object (a real Circle) from the blueprint
c1 = Circle(radius)

# Call the methods using a dot and brackets
print("Area =", c1.calcArea())
print("Circumference =", c1.calcCircumference())