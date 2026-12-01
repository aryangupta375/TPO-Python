# Animal is the parent class. It is only a plan, so its methods are empty.
# pass means "do nothing here for now".
class Animal:

    def getName(self):
        pass

    def getNumberofLegs(self):
        pass


# Dog(Animal) means Dog is built from Animal.
# Dog gets the methods of Animal and writes its own real code for them.
class Dog(Animal):

    # __init__ runs automatically when a new Dog is created.
    # It stores the name of the dog.
    def __init__(self, name):
        self.name = name

    # This replaces the empty getName() of Animal with real code
    def getName(self):
        return self.name

    # A dog always has 4 legs
    def getNumberofLegs(self):
        return 4


# Create an object (a real Dog) from the blueprint
d = Dog("sheru")

print("Name of the Dog:", d.getName())
print("Number of legs:", d.getNumberofLegs())