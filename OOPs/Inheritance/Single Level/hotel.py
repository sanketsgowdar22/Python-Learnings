"""
9.	
A hotel manages rooms. 
The base Room class stores room number and price per night. 
A DeluxeRoom subclass adds extra services. 
Question: Write a program to calculate the total cost of a 3-night stay in a deluxe room priced ₹2000 per night with ₹1500 extra services.

"""

class Room:
    def __init__(self,room_number,price):
        self.room_number = room_number
        self.price = price
        
class DeluxeRoom(Room):
    def __init__(self, room_number, price,days,extra_service):
        super().__init__(room_number, price)
        self.days = days
        self.extra_service = extra_service
        
    def total_cost(self):
        print(f"Total Cost for Deluxe Room : {(self.days*self.price) + (self.days*self.extra_service)}")

room1 = DeluxeRoom(105,2000,3,1500)
room1.total_cost()
