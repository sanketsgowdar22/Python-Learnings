"""
7.	A library lends items, then books, and finally eBooks.
Inheritance Chain: LibraryItem → Book → EBook
Class Method: Track how many items are borrowed.
Static Method: Validate if a file format is supported (pdf, epub).
Question: Implement the hierarchy. Use the class method to count borrowed items. Use the static method to check file formats.

"""
class LibraryItem:
    books_count = 0
    
    def __init__(self,lib_name):
        self.name = lib_name
        
    @classmethod
    def borrowed_count(cls):
        LibraryItem.books_count += 1
        
    @classmethod
    def display_count(cls):
        return f"Total Books Borrowed : {LibraryItem.books_count}"
    
class Book(LibraryItem):
    def __init__(self, lib_name,book_name):
        super().__init__(lib_name) 
        self.book_name = book_name
        
class EBook(Book):
    def __init__(self, lib_name, book_name,format):
        super().__init__(lib_name, book_name)
        self.format = format
        EBook.borrowed_count()
        
    @staticmethod
    def check_format(format):
        if format.lower() in ("pdf","epub"):
            return "EBook"
        else:
            return "Hardcopy"
        
b1 = LibraryItem("Central")
b2 = Book("Central","400 days")
b3 = EBook("Central","400 days","pdf")

print(b1.display_count())

print(EBook.check_format("PDF"))
print(EBook.check_format("epub"))
print(EBook.check_format("copy"))
