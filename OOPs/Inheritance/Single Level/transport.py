"""
3.	
A transport company manages vehicles. The base Vehicle class stores vehicle number, fuel capacity, and mileage. 
A Car subclass adds brand and trip calculation. 
Question: Write a program to calculate how much fuel a car consumes for a 500 km trip if mileage is 25 km/litre.

"""

class Vehicle:
    def __init__(self,vehicle_number,fuel_capacity,mileage):
        self.vehicle_number = vehicle_number
        self.fuel_capacity = fuel_capacity
        self.mileage = mileage
        
class Car(Vehicle):
    def __init__(self, vehicle_number, fuel_capacity, mileage,brand,distance):
        super().__init__(vehicle_number, fuel_capacity, mileage)
        self.brand = brand
        self.distance = distance
        
    def display_details(self):
        print("*"*20)
        print(f"Brand : {self.brand}")
        print(f"Vehicle Number : {self.vehicle_number}")
        print(f"Fuel Capacity : {self.fuel_capacity}")
        print(f"Mileage : {self.mileage}")
        
    def trip_calculation(self):
        print(f"Fuel Consumed : {self.distance/self.mileage} litres")
        
car = Car("5761",13,25,"BAJAJ DOMINAR D400",500)
car.display_details()
car.trip_calculation()
