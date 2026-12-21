class grandfather:
    def __init__(self,gname,gasset):
        self.gname = gname
        self.gasset = gasset
        
    def display_grandfather_details(self):
        return f"Grandfather name is {self.gname} with asset of {self.gasset}"
    
class father(grandfather):
    def __init__(self, fname,fasset,gname, gasset):
        super().__init__(gname, gasset)
        self.fname = fname
        self.fasset = fasset
        
    def display_father_details(self):
        return f"Father name is {self.fname} and grand father name is {self.gname} and father's asset will be {self.gasset+self.fasset}"

class son(father):
    def __init__(self, sname,sasset,fname, fasset, gname, gasset):
        super().__init__(fname, fasset, gname, gasset)
        self.sname = sname
        self.asset = sasset
        
    def display_son_details(self):
        return f"Son name is {self.sname} , father name is {self.fname} , grand father name is {self.gname} and son total asset will be {self.asset+self.fasset+self.gasset}"

S = son("Sanket",24000,"SIG",100000,"IG",2500)
print(S.display_son_details())

# Method Overriding

