# Top parent class
class Vehicle:
    def vehicle_info(self, number_of_wheels):
        print("Inside Vehicle class")
        print("Number of Wheels:", number_of_wheels)


# Car inherits from Vehicle
class Car(Vehicle):
    def car_info(self, name):
        print("Inside Car class")
        print("Car Name:", name)


# SportsCar inherits from Car and Vehicle (mix of types = hybrid)
# Keep Car first, then Vehicle. The opposite order gives an error.
class SportsCar(Car, Vehicle):
    def sports_car_info(self, name):
        print("Inside Sports Car class")
        print("Sports Car Name:", name)


s_car = SportsCar()
s_car.vehicle_info(4)
s_car.car_info("Porsche")
s_car.sports_car_info("Ferrari")