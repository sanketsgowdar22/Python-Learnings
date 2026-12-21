"""
7.	
An e-commerce site sells products. 
The base Product class stores product ID, price, and stock. 
A DiscountedProduct subclass applies discounts. 
Question: Write a program to calculate the final price of a product costing ₹2000 with a 15% discount.

"""
class Product:
    def __init__(self,product_ID,price,stock):
        self.product_ID = product_ID
        self.price = price
        self.stock = stock
        
class DiscountedProduct(Product):
    def __init__(self, product_ID, price, stock,discount):
        super().__init__(product_ID, price, stock)
        self.discount = discount
        
    def final_price(self):
        print(f" Final Price : {self.price - (self.price*(self.discount/100))}")

product = DiscountedProduct(101,2000,10,15)
product.final_price()
