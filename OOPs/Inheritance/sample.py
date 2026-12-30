"""
Create an Employee class with:
- Instance variables: name, salary, employee_id.
- Class variable: company_name.
- Instance method: display_details().
- Class method: change_company().
- Static method: validate_salary().
Create three employee objects and demonstrate all three types of methods.
"""

class Employee:
	company_name = "Recursive Coders"

	def __init__(self,name,salary,employee_id):
		self.name = name
		self.salary = salary
		self.employee_id = employee_id
	
	def display_details(self):
		print(f"Employee Name : {self.name}")
		print(f"Employee Salary : {self.salary}")
		print(f"Employee_ID : {self.employee_id}")

	@classmethod
	def change_company(cls,new_company):
		cls.company_name = new_company
		print(f"New Company:{new_company}")
	
	@staticmethod
	def validate_salary(sal):
		if sal >= 25000:
			print("Valid Salary")
		else:
			print("Invalid Salary")

print("*"*20)
emp1 = Employee("Sanket",40000,101)
emp1.display_details()
emp1.change_company("Google")
emp1.validate_salary(40000)

print("*"*20)
emp2 = Employee("Ullas",80000,102)
emp2.display_details()
emp2.change_company("Microsoft")
emp2.validate_salary(80000)

print("*"*20)
emp3 = Employee("Gani",15000,103)
emp3.display_details()
emp3.change_company("River")
emp3.validate_salary(15000)
