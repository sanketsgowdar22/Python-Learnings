class Crop:
    crop_count = 0
    
    def __init__(self):
        self.count_crops()
        
    @classmethod
    def count_crops(cls):
        crop_count += 1
        
    @staticmethod
    def calaculate_pH(pH_value):
        if 7 <= pH_value <= 8:
            print("Normal")
        elif pH_value < 7:
            print("Acidic")
        else:
            print("Basic")
            
class Wheat(Crop):
    def __init__(self,name):
        super().__init__()
        self.name = name
        
    def display_crop(self):
        print(f"Crop Created: {self.name}")
        
    
class Rice(Crop):
    def __init__(self,name):
        super().__init__()
        self.name = name
        
    def display_crop(self):
        print(f"Crop Created: {self.name}") 
        
        
class Corn(Crop):
    def __init__(self,name):
        super().__init__()
        self.name = name
        
    def display_crop(self):
        print(f"Crop Created: {self.name}")  
    

w = Wheat("Wheat")
w.display_crop()
