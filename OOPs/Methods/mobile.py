"""
Mobile Class
Craete a Mobile class with:
    State:brand,price
    Instance Method:show_mobile()
Task:Display mobile details
"""
class Mobile():
    count = 0
    
    def state(self):
        self.brand = input("Enter your Brand of the Mobile:")
        self.price = int(input("Enter your Price of the Mobile:"))
    
    def show_mobile(self):
        Mobile.count += 1
        print(f"Mobile {Mobile.count} Details:\n Brand:{self.brand}\n Price:{self.price}")
        
mob_1 = Mobile()
mob_1.state()
mob_1.show_mobile()

mob_2 = Mobile()
mob_2.state()
mob_2.show_mobile()
