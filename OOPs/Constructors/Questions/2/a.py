class Employee():
    company_name = "Infosys"
    employee_count = 0
    
    def __init__(self,employee_name,employee_id,salary,department):
        self.employee_name = employee_name
        self.employee_id = employee_id
        self.salary = salary
        self.department = department
        
        Employee.employee_count += 1
        
    def display_employee(self):
        print("====== EMPLOYEE DETAILS ======")
        print(f"Employee Name : {self.employee_name}")
        print(f"Employee ID : {self.employee_id}")
        print(f"Salary : {self.salary}")
        print(f"Department : {self.department}")
        print(f"Conmpany Name : {self.company_name}")
        print("="*20)
        
    def update_salary(self,new_salary):
        self.salary = new_salary
    
    @classmethod    
    def change_company_name(cls,new_name):
        cls.company_name = new_name
     
    @classmethod   
    def get_employee_count(cls):
        return cls.employee_count
    
    @staticmethod  
    def check_bonus_eligibility(salary):
        if salary >= 30000:
            return "Eligible"
        else:
            return "Not Eligible"

e1 = Employee("Sanket", 145, 32367, "Dev")
e1.display_employee()
e2 = Employee("Rahul", 146, 25000, "Testing")
e2.display_employee()

e2.update_salary(35890)
e2.change_company_name("TCS")
e2.display_employee()

print(e1.company_name)
print(e2.company_name)
print("Total Employees:",Employee.get_employee_count())
