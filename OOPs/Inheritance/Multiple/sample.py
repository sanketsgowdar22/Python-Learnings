class Father:
    def __init__(self):
        print("Strict")
        super().__init__()
    
    # def char(self):
    #     print("Strict")
        
class Mother:
    def __init__(self):
        print("Silent")
    
    # def char(self):
    #     print("Silent")
        
class Son(Father,Mother):
    def __init__(self):
        # Father.__init__(self)
        # Mother.__init__(self)
        print("Discipline")
        super().__init__()
    
    # def s_char(self):
    #     print("Discipline")
        
s = Son()
# s.s_char()
# s.char()
# s.char()
