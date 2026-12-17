class Animal:
    def __init__(self,name):
        self.name = name
        
    def eat(self):
        return f"{self.name} eats food"
    
    def speak(self):
        return f"{self.name} makes sound"
    
class Dog(Animal):
    
    def eat(self):
        return f"{self.name} eats only Pedigree!!"
    
    def speak(self):
        return f"{self.name} only barks!!"
    
    def reply(self):
        return f"{self.name} comes to me when called"

dog1 = Dog("Jimmy")
print(dog1.eat())
print(dog1.speak())
print(dog1.reply())


