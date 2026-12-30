"""
Program 6: Constructor Execution
Create a hybrid inheritance structure.
Requirements:
1. Define constructors in all classes.
2. Use super().
3. Display constructor execution order.
4. Display the MRO.
5. Ensure the common parent constructor executes only once.
"""

class A:
    def __init__(self):
        print(f"A")
    
class B(A):
    def __init__(self):
        super().__init__()
        print(f"B")

class C(A):
    def __init__(self):
        super().__init__()
        print(f"C")

class D(B,C):
    def __init__(self):
        super().__init__()
        super().__init__()
        print(f"D")
        
d = D()
print(D.mro())


