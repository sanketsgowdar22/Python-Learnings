"""
9.	A company hires employees, then developers, and finally senior developers.
Inheritance Chain: Employee → Developer → SeniorDeveloper
Class Method: Count total employees hired.
Static Method: Validate if a programming language is in the company’s tech stack (Python, Java, C++).
Question: Implement the hierarchy. Use the class method to track hires. Use the static method to validate programming languages.

"""

class Employee:
    employee_count = 0
    
    def __init__(self,name):
        self.name = name
        # Employee.employee_count += 1
        Employee.increment_count()
        
    @classmethod
    def increment_count(cls):
        Employee.employee_count += 1
        
    @classmethod
    def display_count(cls):
        print(f"Total employees : ",Employee.employee_count)
        
class Developer(Employee):
    def __init__(self, name,role):
        super().__init__(name)
        self.role = role
        
class SeniorDeveloper(Developer):
    def __init__(self, name, role,exp):
        super().__init__(name, role)
        self.exp = exp
        
        # self.languages = ['Python','Java','C++']
        
    @staticmethod
    def validate_programing(language):
        if language in ('Python','Java','C++'):
            return True
        else:
            return False
            
employee1 = Employee("Sanket")
employee2 = Developer("Sanket","Python")
employee3 = SeniorDeveloper("Sanket","Python",5)
employee4 = SeniorDeveloper("Sanket","SQL",3)

Employee.display_count()
Developer.display_count()
SeniorDeveloper.display_count()

print(SeniorDeveloper.validate_programing("Python"))
print(SeniorDeveloper.validate_programing("SQL"))
