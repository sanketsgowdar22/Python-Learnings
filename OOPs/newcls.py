class Student:
    count = 0
    
    # def student_details(self):
    #     self.name = input("Enter Name:")
    #     self.age = int(input("Enter the Age:"))
    #     self.marks = int(input("Enter the Marks:"))
    #     self.grade = input("Enter the Grade:")
        
    def display_details(self):
        Student.count += 1
        print(f"Student {Student.count} Details:\n Name:{self.name}\n Age:{self.age}\n Marks:{self.marks}\n Grade:{self.grade}")

# std_1 = Student()
# std_1.student_details()
# std_1.display_details()

# std_2 = Student()
# std_2.student_details()
# std_2.display_details()

std1 = Student()
std1.name = "Sanket"
std1.age = 22
std1.marks = 89
std1.grade = "A"
# Display Student 1 Details
std1.display_details()

std2 = Student()
std2.name = "Gani"
std2.age = 22
std2.marks = 64
std2.grade = "D"
# Display Student 2 Details
std2.display_details()

print(hasattr(std1,"name"))
print(getattr(std1,"name"))
setattr(std1,"place","Sirsi")
print(getattr(std1,"place"))

