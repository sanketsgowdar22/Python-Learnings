class State:
    def __init__(self,s_amt,c_amt):
        self.s_amt = s_amt
        print(f"State Amount:{self.s_amt}")
        super().__init__(c_amt)
        
    
class Central:
    def __init__(self,c_amt):
        self.c_amt = c_amt
        print(f"Central Amount : {self.c_amt}")
        
        
class Farmer(State,Central):
    def __init__(self,s_amt,c_amt):
        super().__init__(s_amt,c_amt)
        
    def display_total(self):
        print(f"Total Amount received : {self.s_amt+self.c_amt}")
    
F = Farmer(5000,6000)
F.display_total()
