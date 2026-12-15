"""
Car Class
Create a Car class with:
    State:brand,model,color
    Instance Method:show_details()
Task:Display details of car.
"""
class Car():
    count = 0
    
    def state(self):
        self.brand = input("Enter the Brand:")
        self.model = input("Enter the Model:")
        self.color = input("Enter the Color:")
        
    def show_details(self):
        Car.count += 1
        print(f"Car {Car.count} Details:\n Brand:{self.brand}\n Model:{self.model}\n Color:{self.color}")

car_1 = Car()
car_1.state()
car_1.show_details()

car_2 = Car()
car_2.state()
car_2.show_details()
