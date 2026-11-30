# A class is a blueprint. Here, the blueprint is for a Person.
class Person:

    # __init__ runs automatically when a new Person is created.
    # It stores the name and age given to it.
    # self means "this person" (the one being created).
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # A function inside a class is called a method.
    # This method gives back the age of this person.
    def getAge(self):
        return self.age


# Create an object (a real Person) from the blueprint
p1 = Person("Aryan", 32)

# Read the name directly using a dot
p_name = p1.name
print("Name =", p_name)

# Call the method using a dot and brackets
p2 = p1.getAge()
print("Age =", p2)