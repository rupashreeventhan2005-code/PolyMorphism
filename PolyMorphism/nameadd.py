class Person:
    def __init__(self,name):
        self.name=name
        
    
    def __add__(self,other):
        return self.name+ " "+other.name

s1=Person("Rupashree")
s2=Person("Venthan")
print("Name:",s1+s2)