"""
Employee Class
Create an employee class with:
    State:emp_id,name,salary
    Instance Method:display_salary()
Task:Print employee name and salary
"""

class Employee():
    count = 0
    
    def state(self):
        self.emp_id = int(input("Enter Employee ID:"))
        self.name = input("Enter Employee Name:")
        self.salary = float(input("Enter the Salary:"))
        
    def display_salary(self):
        Employee.count += 1
        print(f"The salary of {self.name} with ID {self.emp_id} is: {self.salary}")

emp1 = Employee()
emp1.state()
emp1.display_salary()
