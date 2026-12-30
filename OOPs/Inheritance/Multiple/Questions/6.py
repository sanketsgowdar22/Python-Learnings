"""
6.	A conservationist uses a GPSDevice and a DroneCamera to track animals. 
Both define track_animal(). 
The SmartTracker class inherits from both.
Question: How can she ensure both GPS and camera data are collected?
Hint: Use super() so both tracking methods run sequentially.
"""

class GPSDevice:
    def track_animal(self,loc,img_loc):
        self.loc = loc
        print(f"Tracked location using GPSDevice is {self.loc}")
        super().track_animal(loc,img_loc)
        
class DroneCamera:
    def track_animal(self,loc,img_loc):
        self.img_loc = img_loc
        print(f"Location image captured is {self.img_loc}")

class SmartTracker(GPSDevice,DroneCamera):
    def track_animal(self, loc, img_loc):
        return super().track_animal(loc, img_loc)
        
    def display_track_loc(self):
        if self.loc == self.img_loc:
            print("Tracked the location")
        else:
            print("Location not tracked")
            
s = SmartTracker()
s.track_animal("Sirsi","Sirsi")
s.display_track_loc()
