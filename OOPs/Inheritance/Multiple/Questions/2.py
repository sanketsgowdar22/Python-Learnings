"""
2.	A new telescope needs calibration. 
The Optics class adjusts lenses, while the Sensor class adjusts sensitivity. 
Both have calibrate(). The SpaceTelescope class inherits from both.
Question: How can the telescope combine both adjustments when calibrate() is called?
Hint: Use super() in each parent so the final calibration factor is the sum of both.
"""

class Optics:
    # def calibrate(self,power):
    def __init__(self,power,ISO):
        self.power = power
        print(f"The Optics Power:{self.power}")
        super().__init__(ISO)
        
class Sensor:
    # def calibrate(self,ISO):
    def __init__(self,ISO):
        self.ISO = ISO
        print(f"The Senso ISO:{self.ISO}")
        
class SpaceTelescope(Optics,Sensor):
    # def calibrate():
    def __init__(self, power,ISO):
        super().__init__(power,ISO)
        print(f"Total Calibration of Camera is : {self.power+self.ISO}")
        # super().__init__()
        
T = SpaceTelescope(3,700)
