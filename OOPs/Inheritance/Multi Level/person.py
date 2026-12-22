"""
2.	Meera joins a university as a student, then becomes a graduate student, and later a PhD candidate.
Inheritance Chain: Person → Student → PhDCandidate
Class Method: Count how many students are enrolled in the university.
Static Method: Validate if a thesis title length is greater than 20 characters.
Question: Implement the hierarchy. Use the class method to track enrollment. Use the static method to check thesis titles. Demonstrate with multiple students.

"""

class Person:
    def __init__(self,name):
        self.name = name
        
class Student(Person):
    student_count = 0
    
    def __init__(self, name,age):
        super().__init__(name)
        self.age = age
        
        if self.age < 40:
            # print("Student")
            Student.students_count()
        # else:
        #     print("Not a Student")
        
    @classmethod
    def students_count(cls):
        Student.student_count += 1
        
    @classmethod
    def display_count(cls):
        return f"Total Students enrolled : {Student.student_count}"
    
class PhDCandidate(Student):
    def __init__(self, name, age,thesis):
        super().__init__(name, age)
        self.thesis = thesis
        
    @staticmethod
    def validate_thesis(thesis_title):
        if len(thesis_title) > 20:
            return "Valid"
        else:
            return "Invalid"

std1 = Person("Sanket")
std2 = Student("Sanket",20)
std3 = Student("Gani",22)
std3 = PhDCandidate("Sandy",22,"Gaming Industry")

print(Student.display_count())

print(PhDCandidate.validate_thesis("Herbal Life Science for Humans & Animals"))
print(PhDCandidate.validate_thesis("Herbal Life"))
