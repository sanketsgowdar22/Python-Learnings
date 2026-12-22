"""
8.	An academy trains athletes, then runners, and finally marathon runners.
Inheritance Chain: Athlete → Runner → MarathonRunner
Class Method: Count how many athletes are registered.
Static Method: Validate if a marathon completion time is realistic (>2 hours).
Question: Build the hierarchy. Use the class method to track registrations. Use the static method to check marathon times.

"""

class Athlete:
    athlete_count = 0
    
    def __init__(self,name):
        self.name = name
        Athlete.increment_count()
    
    @classmethod
    def increment_count(cls):
        Athlete.athlete_count += 1
    
    @classmethod   
    def display_count(cls):
        print(f"The Total Athlete Count : {Athlete.athlete_count}")
        
class Runner(Athlete):
    def __init__(self, name,time):
        super().__init__(name)
        self.time = time
        
class MarathonRunner(Runner):
    def __init__(self, name, time,realistic):
        super().__init__(name, time)
        self.realistic = realistic
        
    @staticmethod
    def realistic_runner(time):
        if time > 2:
            return True
        else:
            return False
        
runner1 = Athlete("Sanket")
runner2 = Runner("Sanket",1.5)
runner3 = MarathonRunner("Sanket",2,"Yes")

Athlete.increment_count()

print("Real Marathon Runners at 5 hrs:",MarathonRunner.realistic_runner(5))
print("Real Marathon Runners at 2 hrs:",MarathonRunner.realistic_runner(2))
