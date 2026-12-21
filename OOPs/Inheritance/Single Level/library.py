"""
4.	
A library sells books. The base Book class stores title, author, and price. 
An EBook subclass adds file size and discount. 
Question: Create a program to apply a 10% discount on an ebook priced at ₹400 and display the final price.

"""

class Book:
    def __init__(self,title,author,price):
      self.title = title
      self.author = author
      self.price = price
      
class EBook(Book):
    def __init__(self, title, author, price,file_size,discount):
       super().__init__(title, author, price)  
       self.file_size = file_size
       self.discount = discount
       
    def display_details(self):
        print("*"*20)
        print(f"Title of the Book : {self.title}")
        print(f"Author : {self.author}")
        print(f"Price : {self.price}")
        print(f"File Size : {self.file_size}")
        print(f"Discount : {self.discount}")
        
    def final_prize(self):
        print(f"Final Prize after 10% discount : {self.price - (self.price*(self.discount/100))}")

B = EBook("Heli Hogu Karan","Ravi Belgere",400,"180Mb",10)
B.display_details()
B.final_prize()
