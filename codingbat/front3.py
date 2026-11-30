def front3(str):
    if len(str) <= 3:
        return str*3
    if len(str) > 3:
        return str[:3]*3
            
print(front3("abc"))
print(front3("Java"))
print(front3("ab"))
print(front3("a"))
print(front3(""))
print(front3("Chocolate"))
            
    
        
