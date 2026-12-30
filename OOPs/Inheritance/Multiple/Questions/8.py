"""
8.	A coach evaluates players using SpeedAnalysis and StaminaAnalysis, 
both with evaluate_player(). 
The PerformanceReport class inherits from both.
Question: How can the coach generate a weighted performance score?
Hint: Use super() so both metrics contribute to the final evaluation.
"""
class SpeedAnalysis:
    def evaluate_player(self,speed,stamina):
        self.speed = speed
        print(f"Speed of the Player: {self.speed} kM/hr")
        super().evaluate_player(speed,stamina)
        
class StaminaAnalysis:
    def evaluate_player(self,speed,stamina):
        self.stamina = stamina
        print(f"Stamina of the player is {self.stamina}")
        
class PerformanceReport(SpeedAnalysis,StaminaAnalysis):
    def evaluate_player(self, speed,stamina):
        return super().evaluate_player(speed,stamina)
    
    def weighted_performance(self):
        if self.speed >= 40 and self.stamina.lower() == "good":
            print("Fit")
        else:
            print("Unfit")
            
p = PerformanceReport()
p.evaluate_player(45,"GOOD")
p.weighted_performance()
