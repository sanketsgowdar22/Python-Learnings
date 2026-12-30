class Employee:
    def __init__(self,name,age,hireyear):
        self.name = name
        self.age = age
        self.hireyear = hireyear
        
    def display_employee(self):
        print("Employee Details:")
        print(f"Name:{self.name}")
        print(f"Age:{self.age}")
        print(f"Hired:{self.hireyear}")
        
class Manager(Employee):
    def __init__(self, name, age, hireyear,role,exp):
        super().__init__(name, age, hireyear)
        self.role = role
        self.exp = exp
        
    def display_manager(self):
        print("Manager Details:")
        print(f"Name:{self.name}")
        print(f"Age:{self.age}")
        print(f"Hired:{self.hireyear}")
        print(f"Role:{self.role}")
        print(f"Experience:{self.exp}")
        
class Developer(Employee):
    def __init__(self, name, age, hireyear,lang):
        super().__init__(name, age, hireyear)
        self.lang = lang
    
    def display_developer(self):
        print("Developer Details:")
        print(f"Name:{self.name}")
        print(f"Age:{self.age}")
        print(f"Hired:{self.hireyear}")
        print(f"Language:{self.lang}")
        
class Tester(Employee):
    def __init__(self, name, age, hireyear,type):
        super().__init__(name, age, hireyear)
        self.type = type
    
    def display_tester(self):
        print("Tester Details:")
        print(f"Name:{self.name}")
        print(f"Age:{self.age}")
        print(f"Hired:{self.hireyear}")
        print(f"Type:{self.type}")
        
E = Employee("Sanket",22,2026)
E.display_employee()
print("*"*20)
M = Manager("Sanket",22,2026,"Dev",2)
M.display_manager()
print("*"*20)
D = Developer("Sanket",22,2026,"Python")
D.display_developer()
print("*"*20)
T = Tester("Sanket",22,2026,"Manual")
T.display_tester()
