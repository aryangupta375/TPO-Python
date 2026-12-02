# Base class (the top parent)
class Vehicle:
    def vehicle_info(self):
        print("Inside Vehicle class")


# Car gets everything from Vehicle
class Car(Vehicle):
    def car_info(self):
        print("Inside Car class")


# RaceCar gets everything from Car (and also from Vehicle)
class RaceCar(Car):
    def racecar_info(self):
        print("Inside RaceCar class")


# Make an object of the last class
c1 = RaceCar()

# This one object can use methods of all three classes
c1.vehicle_info()
c1.car_info()
c1.racecar_info()