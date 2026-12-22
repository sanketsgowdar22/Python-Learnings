"""
3.	A factory produces vehicles, then cars, and finally electric cars.
Inheritance Chain: Vehicle → Car → ElectricCar
Class Method: Track how many cars of each type are manufactured.
Static Method: Validate if a given battery capacity is realistic (>30 kWh).
Question: Build the hierarchy. Use the class method to count vehicles. Use the static method to check battery capacity for electric cars.

"""

class Vehicle:
    def __init__(self,vehicle_cat):
        self.vehicle_category = vehicle_cat
        
class Car(Vehicle):
    car_count = 0
    
    def __init__(self, vehicle_cat,car_cat):
        super().__init__(vehicle_cat)
        self.car_cat = car_cat
        Car.count_cars()
        
    @classmethod
    def count_cars(cls):
        Car.car_count += 1
        
    @classmethod
    def display_count(cls):
        return f"Cars Count : {Car.car_count}"
    
class ElectricCar(Car):
    def __init__(self, vehicle_cat, car_cat,bat_cap):
        super().__init__(vehicle_cat, car_cat)
        self.bat_cap = bat_cap
        
    @staticmethod
    def check_realistic(capacity):
        if capacity > 30:
            return "Realistic"
        else:
            return "Not Realistic"

car1 = Vehicle("4 Wheeler")
car2 = Car("4 Wheeler","Diesel")
car3 = ElectricCar("4 Wheeler","Diesel",25)

print(Car.car_count)

print(ElectricCar.check_realistic(35))        
print(ElectricCar.check_realistic(25))  
