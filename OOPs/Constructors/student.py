class Student():
    def __init__(self,name,roll_number,marks):
        self.name = name
        self.roll_number = roll_number
        self.marks = marks
        
    def display_details(self):
        print("*"*20)
        print(f"Student Name: {self.name}")
        print(f"Student Roll Number: {self.roll_number}")
        print(f"Student Marks: {self.marks}")

std_name = input("Enter student name:")
std_roll_number = int(input("Enter roll number of student:"))
std_marks = int(input("Enter the marks:"))
       
std1=Student(std_name,std_roll_number,std_marks)
std1.display_details()
std2 = Student("Sanket",145,88)
std2.display_details()


# students = []
# for i in range(2):
#     std_name = input("Enter student name:")
#     std_roll_number = int(input("Enter roll number of student:"))
#     std_marks = int(input("Enter the marks:"))
#     students.append(Student(std_name,std_roll_number,std_marks))
    
# for std in students:
#     std.display_details()
