"""
5.	
A restaurant manages menu items. The base MenuItem class stores name and price. 
A ComboMeal subclass stores multiple items and calculates total. 
Question: Write a program to calculate the total cost of a combo meal containing 3 items priced ₹120, ₹150, and ₹200.

"""

class MenuItem:
    def __init__(self,name,price):
        self.name = name
        self.price = price
        
class ComboMeal(MenuItem):
    def __init__(self, name, price,pizza,cake,cola): # here lets pass the amount of each item
        super().__init__(name, price)
        self.pizza = pizza
        self.cake = cake
        self.cola = cola
        
    def calculate_total(self):
        print(f" Total : {self.pizza+self.cake+self.cola} ")
        
item = ComboMeal("ComboMeal",250,100,39,19)
item.calculate_total()
