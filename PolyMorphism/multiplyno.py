class Calculator:
    def add(self,a,b,c=0):
        return a*b*c
calc=Calculator()
print(calc.add(10,20))
print(calc.add(10,20,30))

#another method
class Item:
    def __init__(self,price):
        self.price=price
    def __mul__(self,other):
        return self.price*other.price
i1=Item(5)
i2=Item(10)
print("Total Cost:",i1*i2)