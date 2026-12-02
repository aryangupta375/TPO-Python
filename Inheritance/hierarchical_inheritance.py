# Parent class
class Vehicle:
    def info(self):
        print("This is a vehicle.")


# Car is a child of Vehicle
# It writes its own info() method. This is called overriding.
class Car(Vehicle):
    def info(self, name):
        print("This is a car named", name)


# Truck is also a child of Vehicle
class Truck(Vehicle):
    def info(self, name):
        print("This is a truck named", name)


# Each child uses its own version of info()
obj1 = Car()
obj1.info("Toyota")

obj2 = Truck()
obj2.info("Ford")

# The parent still uses its own version
obj3 = Vehicle()
obj3.info()