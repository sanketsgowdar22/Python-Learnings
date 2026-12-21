"""
10.	
A company manages employees. 
The base Employee class stores name and salary. 
A Manager subclass adds bonus. 
Question: Create a program to calculate the total salary of a manager earning ₹50,000 with a ₹10,000 bonus.

"""

class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary
        
class Manager(Employee):
    def __init__(self, name, salary,bonus):
        super().__init__(name, salary)
        self.bonus = bonus
        
    def total_salary(self):
        print(f"Total salary : {self.salary+self.bonus}")
        
manager1 = Manager("Sanket",50000,10000)
manager1.total_salary()
