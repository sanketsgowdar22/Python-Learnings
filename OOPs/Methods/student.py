"""
Student Class
Create a Student class with:
    State:name,roll_no
    Instance Method:display_info
Task:Create 2 student objects and display their information
"""

class Student():
    count = 0
    def state(self):
        self.name = input("Enter your Name:")
        self.roll_no = input("Enter your Roll_Number:")
    
    def display_info(self):
        Student.count += 1
        print(f"Student {Student.count} Details:\n Name:{self.name}\n Roll Number:{self.roll_no}")
        
std_1 = Student()
std_1.state()
std_1.display_info()

std_2 = Student()
std_2.state()
std_2.display_info()
