"""
Pizza Class
Create a Pizza class with:
    State:size,topping
    Instance Method:show_order()
Task:Display the pizza order details
"""

class Pizza():
    count = 0
    
    def state(self):
        self.size = input("Enter your size of pizza:")
        self.topping = input("Enter your preffered toppings:")
    
    def show_order(self):
        Pizza.count += 1
        print(f"The Pizza with size {self.size}, comes with toppings {self.topping}")
        
pizza_1 = Pizza()
pizza_1.state()
pizza_1.show_order()

pizza_2 = Pizza()
pizza_2.state()
pizza_2.show_order()
