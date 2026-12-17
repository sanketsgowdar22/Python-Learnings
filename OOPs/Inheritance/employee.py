# Using super() in Derieved class or Sub class
class Employee:
    
    def __init__(self,emp_name,emp_id,emp_sal,emp_dept):
        self.emp_name = emp_name
        self.emp_id = emp_id
        self.emp_sal = emp_sal
        self.emp_dept = emp_dept
        
class Developer(Employee):
    
    def __init__(self, emp_name, emp_id, emp_sal, emp_dept,emp_exp,emp_role):
        super().__init__(emp_name, emp_id, emp_sal, emp_dept)
        self.emp_exp = emp_exp
        self.emp_role = emp_role
        
    def employee_details(self):
        print("*"*20)
        print(f"EMployee Name:{self.emp_name}")
        print(f"Employee ID:{self.emp_id}")
        print(f"Employee Salary:{self.emp_sal}")
        print(f"Employee Department:{self.emp_dept}")
        print(f"Employee Experience:{self.emp_exp}")
        print(f"Employee Role:{self.emp_role}")
        print("*"*20)
        
d1 = Developer("Sanket",145,43089,"Dev",2,"AI Dev")
d1.employee_details()
