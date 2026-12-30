"""
Program 5: Demonstrate the Diamond Problem
Create four classes:
       A
      / \
     B   C
      \ /
       D

Requirements:
1. Define the same method in A, B and C. 
2. Create an object of D.
3. Call the method.
4. Check which method executes.
5. Display the MRO.
"""

class A:
       def display_record(self):
              print(f"A")

class B(A):
       def display_record(self):
              print(f"B")

class C(A):
       def display_record(self):
              print(f"C")

class D(B,C):
       def display_record(self):
              print(f"D")

d = D()
print(D.mro())
d.display_record()
