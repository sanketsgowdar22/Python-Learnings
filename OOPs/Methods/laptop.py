"""
Laptop Class
Create a Laptop class with:
    State:brand,ram
    Instance Method:show_specs()
Task:Display laptop specifications.
"""

class Laptop():
    count = 0
    
    def state(self):
        self.brand = input("Enter your Laptop Brand:")
        self.ram = int(input("Enter your RAM in GB's:"))
    
    def show_specs(self):
        Laptop.count += 1
        print(f"The {Laptop.count} is of brand {self.brand}, with RAM {self.ram}GB.")
        
        
lap_1 = Laptop()       
lap_1.state()
lap_1.show_specs()

lap_2 = Laptop()       
lap_2.state()
lap_2.show_specs()
