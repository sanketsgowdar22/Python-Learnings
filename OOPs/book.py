"""
Book Class
Create a Book class with:
    State:title,author
    Instance Method:display_book()
Task:Print book title with author.
"""
class Book():
    count = 0
    
    def state(self):
        self.title = input("Enter your title of the book:")
        self.author = input("Enter your author of the book:")
    
    def display_book(self):
        Book.count += 1
        print(f"The Book {self.title} with author {self.author}.")
        
book_1 = Book()
book_1.state()
book_1.display_book()

book_2 = Book()
book_2.state()
book_2.display_book()
