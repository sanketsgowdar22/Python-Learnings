"""
CricketPlayer Class
Create a CricketPlayer class with:
    State:name,team
    Instance Method:player_info()
Task:Create two player objects and display their details
"""

class CricketPlayer():
    count = 0
    
    def state(self):
        self.name = input("Enter Name of the Player:")
        self.team = input("Enter Team name of the Player:")
    
    def player_info(self):
        CricketPlayer.count += 1
        print(f"The Player {self.name} will be playing in {self.team} Team.")
 
player_1 = CricketPlayer()       
player_1.state()
player_1.player_info()

player_2 = CricketPlayer()       
player_2.state()
player_2.player_info()
