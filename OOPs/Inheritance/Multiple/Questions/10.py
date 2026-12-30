"""
10.	A robot must plan its path using ObstacleDetection and EnergyOptimizer, 
both with plan_path(). 
The SmartRobot class inherits from both.
Question: How can the robot ensure both constraints are applied to its path length?
Hint: Use super() so the final path considers obstacles and energy efficiency.
"""

class ObstacleDetection:
    def plan_path(self,obstacle,energy):
        self.obstacle = obstacle
        print(f"Robot path finds {self.obstacle}")
        super().plan_path(obstacle,energy)

class  EnergyOptimizer:
    def plan_path(self,obstacle,energy):
        self.energy = energy
        print(f"Energy of Robot is {self.energy} %.")
        
class SmartRobot(ObstacleDetection,EnergyOptimizer):
    def plan_path(self, obstacle, energy):
        return super().plan_path(obstacle, energy)
    
    def robo_efficiency(self):
        if self.obstacle.lower() in ("rock","compound","pit"):
            if self.energy > 50:
                print("Go through the Obstacle.")
            elif self.energy <= 10:
                print("Avoid Moments and Inform Guide")
            else:
                print("Avoid the Obstacle and check for other paths.")
        else:
            print("Can take that path.")
            
robo = SmartRobot()
robo.plan_path("Rock",67)
robo.robo_efficiency()
print("*"*20)
robo.plan_path("Rock",40)
robo.robo_efficiency()
print("*"*20)
robo.plan_path("Road",67)
robo.robo_efficiency()
print("*"*20)
robo.plan_path("Rock",10)
robo.robo_efficiency()
           
