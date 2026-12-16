class Student():
    school_name = "JNV"
    
    def __init__(self,name,roll_number,marks):
        self.student_name = name
        self.roll_number = roll_number
        self.marks = marks
        
    def display_details(self):
        print("====== STUDENT DETAILS ======")
        print(f"Student Name:{self.student_name}")
        print(f"Student Roll_Number:{self.roll_number}")
        print(f"Student Marks:{self.marks}")
        print("*"*20)
        
    def update_marks(self,new_marks):
        self.marks = new_marks
        
    @classmethod
    def change_school_name(cls,new_name):
        cls.school_name = new_name
        
    @staticmethod
    def check_result(marks):
        if marks > 35:
            return "Pass"
        else:
            return "Fail"
        
s1 = Student("Pradeep", 101, 85)
s2 = Student("Rahul", 102, 28)
s1.display_details()
s2.display_details()

s1.update_marks(95)
s1.display_details()

s2.update_marks(68)
s2.display_details()

print(Student.check_result(s1.marks))
print(Student.check_result(s2.marks))
Student.change_school_name("XYZ School")
print(Student.school_name)
