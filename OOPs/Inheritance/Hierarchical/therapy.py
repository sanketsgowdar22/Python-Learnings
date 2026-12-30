"""
A rehabilitation center offers physiotherapy and occupational therapy. 
The director wants to know how many therapy sessions are conducted overall, and whether patient IDs are valid before scheduling.
	Base class: TherapySession → Derived: Physiotherapy, OccupationalTherapy
	Task: Write a class method to count sessions and a static method to validate patient IDs.
"""

class TherapySession:
    count = 0 
    
    def __init__(self,name,age):
        self.name = name
        self.age = age
        TherapySession.count += 1
        
    @classmethod   
    def display_count(cls):
        print(f"Total Patient Count is : {TherapySession.count}")
    
    @staticmethod   
    def validate_patient(pat_id):
        if pat_id.startswith("PATS"):
            print("Valid Patient")
        else:
            print("Invalid Patient ID") 
        
class Physiotherapy(TherapySession):
    def __init__(self, name, age,taken):
        super().__init__(name, age)
        self.taken = taken
        
        if taken in ("YES","yes","Y","y"):
            print("Session Taken")
        else:
            print("Not taken any session")
        
class OccupationalTherapy(TherapySession):
    def __init__(self, name, age,time):
        super().__init__(name, age)
        self.time = time
        
        if time == 15:
            print("Valid Timed Session")
        else:
            print("Session timedout")
    
    def display_session(self):
        print("Shows the time of the session",{self.time})
        
p1 = Physiotherapy("Sanket",22,"YES")
p1.display_count()
p1.validate_patient("PATS145")

p2 = OccupationalTherapy("Sanket",22,15)
p2.display_count()
p2.validate_patient("PATS145")


