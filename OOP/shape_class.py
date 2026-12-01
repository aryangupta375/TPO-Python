# Shape is only a plan. It has two empty methods with no real code yet.
# pass means "do nothing here for now".
class Shape:

    def calc_area(self):
        pass

    def cal_peri(self):
        pass


# Circle is the class that actually does the calculations
class Circle:

    # __init__ runs automatically when a new Circle is created.
    # It stores the radius.
    def __init__(self, r):
        self.r = r

    # Area = 3.14 * radius * radius
    def calc_area(self):
        return 3.14 * self.r * self.r

    # Perimeter (circumference) = 2 * 3.14 * radius
    def cal_peri(self):
        return 2 * 3.14 * self.r


# Take the radius from the user
r = int(input("Enter radius of circle: "))

# Create an object (a real Circle) from the blueprint
circle = Circle(r)

# round(number, 2) keeps only 2 digits after the decimal point
c_area = round(circle.calc_area(), 2)
c_peri = round(circle.cal_peri(), 2)

print("Area of circle:", c_area)
print("Perimeter of circle:", c_peri)