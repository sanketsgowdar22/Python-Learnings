"""
1.	 Dr. Meera is preserving a 2,000-year-old artifact. 
She uses ChemicalTreatment and ClimateControl methods. 
Both classes define preserve_artifact(). 
She creates a MuseumPreservation class that inherits from both.
Question: How can she ensure both treatments are applied when she calls preserve_artifact()?
Hint: Think about cooperative super() calls so each parent’s method contributes to the final preservation score.
"""

class ChemicalTreatment:
    # def preserve_artifact():
    def __init__(self):
        print("Preserve Artifact using Chemicals")
        super().__init__()
    
class ClimateControl:
    # def preserve_artifact():
    def __init__(self):
        print("Preserve Artifact from Climate Conditions")
    
class MuseumPreservation(ChemicalTreatment,ClimateControl):
    def preserve_artifact():
        print("Uses both methods:")
        super().__init__()
        
A = MuseumPreservation()
        
