"""
Program 2: School Management
Create:
- Person
- Student
- Teacher
- TeachingAssistant
Display the details of a teaching assistant.
"""

class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age
        
    def display_person(self):
        print(f"Person with name {self.name} and age {self.age}")
        
class Student(Person):
    def __init__(self, name, age,std_id):
        Person.__init__(self,name, age)
        self.std_id = std_id
    
    def display_student(self):
        print(f"Student with name {self.name} , age {self.age} and ID {self.std_id}")
        
class Teacher(Person):
    def __init__(self, name, age,sub):
        Person.__init__(self,name, age)
        self.sub = sub
        
    def display_teacher(self):
        print(f"Teacher with name {self.name} , age {self.age} teaches {self.sub} subject.")
        
class TeachingAssistant(Student,Teacher):
    def __init__(self, name, age, std_id,sub):
        Student.__init__(self,name, age, std_id)
        Teacher.__init__ (self,name, age, sub)
        
    def display_teachingassistant(self):
        print("*"*20)
        print(f"TeachingAssistant Details:")
        print(f"Name : {self.name}")
        print(f"Age : {self.age}")
        print(f"STU_ID : {self.std_id}")
        print(f"Subject : {self.sub}")

T = TeachingAssistant("Sanket", 22, 145, "PYTHON")
T.display_teachingassistant()   
