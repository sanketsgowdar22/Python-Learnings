"""
Program 3: Vehicle Management System
Create:
- Vehicle
- Car
- Bike
- HybridVehicle
Requirements:
- Vehicle should contain brand.
- Car should contain seating capacity.
- Bike should contain mileage.
- HybridVehicle should inherit from Car and Bike.
- Display all properties.
"""

class Vehicle:
    def __init__(self,brand):
        self.brand = brand
        
    def display_vehicle(self):
        print(f"Brand of Vehicle: {self.brand}")
        
class Car(Vehicle):
    def __init__(self, brand,capacity):
        Vehicle.__init__(self,brand)
        self.capacity = capacity
        
    def display_car(self):
        print(f"Car is of brand {self.brand} with capacity {self.capacity}")
        
class Bike(Vehicle):
    def __init__(self, brand,mileage):
        Vehicle.__init__(self,brand)
        self.mileage = mileage
        
    def display_bike(self):
        print(f"Bike of brand {self.brand} with mileage {self.mileage}")
        
class HybridVehicle(Car,Bike):
    def __init__(self, brand, capacity,mileage):
        Car.__init__(self,brand, capacity)
        Bike.__init__(self,brand,mileage)
        
    def display_hybridvehicle(self):
        print(f"HybridVehicle of brand {self.brand} with capacity {self.capacity} gives mileage {self.mileage}")
    
H = HybridVehicle("BMW",2,26)
H.display_hybridvehicle()
H.display_vehicle()
H.display_car()
H.display_bike()
        
        
