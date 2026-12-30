class A:
    def display(self):
        print("A")

class B(A):
    def display(self):
        super().display()
        print("B")
        
class C(A):
    def display(self):
        super().display()
        print("C")
        
class D(B,C):
    def display(self):
        super().display()
        print("D")
        
obj = D()
obj.display()
