"""
Program 1: Employee Management
Create the following classes:
- Person
- Employee
- Manager
- TeamLeader
Requirements:
- Person should contain name and age.
- Employee should contain employee ID.
- Manager should contain department.
- TeamLeader should inherit from Employee and Manager.
- Display all details.
"""

class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age
        
    def display_person(self):
        print(f"Person with name {self.name} and age {self.age}")
        
class Employee(Person):
    def __init__(self, name, age,emp_id):
        Person.__init__(self,name, age)
        self.emp_id = emp_id
    
    def display_employee(self):
        print(f"Employee with name {self.name} , age {self.age} and ID {self.emp_id}")
        
class Manager(Person):
    def __init__(self, name, age,dept):
        Person.__init__(self,name, age)
        self.dept = dept
        
    def display_manager(self):
        print(f"Manager with name {self.name} , age {self.age} works in {self.dept} department.")
        
class TeamLeader(Employee,Manager):
    def __init__(self, name, age, emp_id,dept):
        Employee.__init__(self,name, age, emp_id)
        Manager.__init__ (self,name, age, dept)
        
    def display_teamleader(self):
        print("*"*20)
        print(f"TeamLeader Details:")
        print(f"Name : {self.name}")
        print(f"Age : {self.age}")
        print(f"ID : {self.emp_id}")
        print(f"Dept : {self.dept}")

T = TeamLeader("Sanket", 22, 145, "DEV")
T.display_teamleader()       
