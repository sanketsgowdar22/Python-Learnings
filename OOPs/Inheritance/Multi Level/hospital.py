"""
4.	A hospital has departments, and each department has doctors.
Inheritance Chain: Hospital → Department → Doctor
Class Method: Count total doctors across all departments.
Static Method: Validate if a doctor’s license number follows a format (e.g., starts with “DOC” and has 5 digits).
Question: Create the hierarchy. Use the class method to track doctors. Use the static method to validate license numbers.

"""

class Hospital:
    doctors_count = 0
    
    def __init__(self,name):
        self.name = name
        # Hospital.increment_count()
        
    @classmethod
    def display_doctor_count(cls):
        return f"Total doctors in Hospital : {Hospital.doctors_count}"

class Department(Hospital):
    def __init__(self, name,dept_name):
        super().__init__(name)
        self.dept_name = dept_name
        
class Doctor(Department):
    def __init__(self, name, dept_name,role):
        super().__init__(name, dept_name)
        self.role = role
        Doctor.increment_count()
        
    @classmethod
    def increment_count(cls):
        Hospital.doctors_count += 1
        
    @staticmethod
    def validate_doctor(doc_number):
        if doc_number.startswith("DOC") and len(doc_number) == 8 and doc_number[3:].isdigit():
            return "Valid License"
        else:
            return "Invalid License"
        
doc1 = Hospital("KIMS")
doc1 = Department("JJM","Dental")
doc1 = Doctor("AIMS","Cardio","Surgeon")

print(doc1.display_doctor_count())

print(Doctor.validate_doctor("DOC12345"))
print(Doctor.validate_doctor("DO12345"))
print(Doctor.validate_doctor("DOC1235"))
print(Doctor.validate_doctor("DOCABCDE"))
