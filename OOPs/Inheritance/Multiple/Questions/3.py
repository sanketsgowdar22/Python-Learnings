"""
3.	Ravi wants to check his farm’s soil.
He has a NutrientCheck class and a MoistureCheck class, both with analyze_soil(). 
He builds a SoilReport class that inherits from both.
Question: How can he make sure both checks contribute to the soil quality score?
Hint: Cooperative inheritance with super() ensures no check is skipped.
"""

class NutrientCheck:
    def analyze_soil(self,nutient_score,moisture_content):
        self.nutrient_score = nutient_score
        super().analyze_soil(moisture_content)
        
        if 50 <= nutient_score <= 70:
            print("Good")
        else:
            print("Check out for good Nutrients")

class MoistureCheck:
        def analyze_soil(self,mositure_content):
            self.mositure_content = mositure_content
            
            if mositure_content.lower() == "yes" or mositure_content.lower() == "y":
                print("Soil Check Passed")
            else:
                print("Soil Check Failed")                
            
class SoilReport(NutrientCheck,MoistureCheck):
    def analyze_soil(self, name,nutient_score,moisture_content):
        self.name = name
        print(f"Final Soil Report of {self.name}:")
        return super().analyze_soil(nutient_score,moisture_content)
    
    
S = SoilReport()
S.analyze_soil("Ravi",60,"y")
S.analyze_soil("Ravi",40,"n")


