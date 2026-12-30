"""
5.	
A restaurant manages menu items. 
The base MenuItem class stores name and price. 
A ComboMeal subclass stores multiple items and calculates total. 
Question: Write a program to calculate the total cost of a combo meal containing 3 items priced ₹120, ₹150, and ₹200.

"""

class MenuItem:
    def __init__(self,name):
        self.name = name

class ComboMeal(MenuItem):
    def __init__(self, name, price1, price2, price3):
        super().__init__(name)
        self.item1_price = price1
        self.item2_price = price2
        self.item3_price = price3
        
    def calculate_total(self):
        print(f"Total Amount of {self.name}: {self.item1_price+self.item2_price+self.item3_price} ")
        
item = ComboMeal("ComboMeal",120,150,200)
item.calculate_total()
