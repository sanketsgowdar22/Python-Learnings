"""
7.	
A marine biologist measures coral health using a ChemicalSensor and a LightSensor. 
Both define measure_coral_health(). The CoralLab class inherits from both.
Question: How can she combine both sensor readings into one coral health index?
Hint: Cooperative super() calls can add both scores.
"""

class ChemicalSensor:
    def measure_coral_health(self,chemical,light):
        self.chemical = chemical
        print(f"Chemical used to measure coral health is : {self.chemical}")
        super().measure_coral_health(chemical,light)

class LightSensor:
    def measure_coral_health(self,chemical,light):
        self.light = light 
        print(f"Light used to measure the coral health is : {self.light}")

class CoralLab(ChemicalSensor,LightSensor):
    def measure_coral_health(self, chemical, light):
        return super().measure_coral_health(chemical, light)
    
    def coral_health_index(self):
        if self.chemical >= 45 and self.light == "Blue":
            print("Good")
        else:
            print("In Danger")
            
c = CoralLab()
c.measure_coral_health(40,"Red")
c.coral_health_index()
c.measure_coral_health(45,"Blue")
c.coral_health_index()
