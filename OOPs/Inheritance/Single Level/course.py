"""
6.	
An institute offers courses. 
The base Course class stores course name and duration. 
An OnlineCourse subclass adds platform and fee details. 
Question: Create a program to calculate average fee per student if 50 students enroll in a course costing ₹1,00,000 in total.

"""

class Course:
    def __init__(self,course_name,duration):
        self.course_name = course_name
        self.duration = duration
        
class OnlineCourse(Course):
    def __init__(self, course_name, duration,platform,fee):
        super().__init__(course_name, duration)
        self.platform = platform
        self.fee = fee
        
    def calculate_average(self):
        print(f"Average fee per student : {self.fee/50}")
        
student = OnlineCourse("Python Full Stack","6 Months","Byjus",100000)
student.calculate_average()
