"""
5.	A customer buys products, then electronics, and finally smartphones.
Inheritance Chain: Product → Electronics → Smartphone
Class Method: Track total products sold.
Static Method: Validate if a discount percentage is between 0–50%.
Question: Implement the hierarchy. Use the class method to count sales. Use the static method to check discount validity.

"""
class Product:
    product_count = 0
    
    def __init__(self,name):
        self.name = name
        Product.produts_count()
        
    @classmethod
    def produts_count(cls):
        Product.product_count += 1
        
    @classmethod
    def display_count(cls):
        return f"Total Products : {Product.product_count}"
    
class Electronics(Product):
    def __init__(self, name,category):
        super().__init__(name)
        self.category = category
        
class Smartphone(Electronics):
    def __init__(self, name, category,price):
        super().__init__(name, category)
        self.price = price
        
    @staticmethod
    def validate_discount(discount):
        if 0 <= discount <= 50:
            return "Discount Applies"
        else:
            return "Discount not Applies"
        
prd1 = Product("Smartphone")
prd2 = Electronics("Smartphone","Electronics")
prd3 = Smartphone("Smartphone","Electronics",50000)

print(Smartphone.display_count())

print(Smartphone.validate_discount(50))
print(Smartphone.validate_discount(60))
print(Smartphone.validate_discount(25))
        
