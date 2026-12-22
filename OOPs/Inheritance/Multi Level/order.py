"""
10.	A customer places an order, then an online order, and finally an express order.
Inheritance Chain: Order → OnlineOrder → ExpressOrder
Class Method: Count total orders placed.
Static Method: Validate if delivery time is feasible (<60 minutes).
Question: Build the hierarchy. Use the class method to track orders. Use the static method to check delivery times.

"""

class Order:
    order_count = 0
    
    def __init__(self,ord_no):
        self.ord_no = ord_no
        Order.orders_count()
        
    @classmethod
    def orders_count(cls):
        Order.order_count += 1
        
    @classmethod
    def display_count(cls):
        return f"Total number of orders : {Order.order_count}"
    
class OnlineOrder(Order):
    def __init__(self, ord_no,add):
        super().__init__(ord_no)        
        self.add = add
        
class ExpressOrder(OnlineOrder):
    def __init__(self, ord_no, add,extra_charge,time):
        super().__init__(ord_no, add)
        self.extra_charge = extra_charge
        self.time = time
        
    @staticmethod
    def feasibility(time):
        if time < 60:
            return "Express"
        else:
            return "Normal"

ord1 = Order(123)
ord2 = OnlineOrder(123,"ITC Layout")
ord2 = ExpressOrder(123,"Income Tax Layout",50,55)

print(ord2.display_count())

print(ExpressOrder.feasibility(46))
print(ExpressOrder.feasibility(66))
