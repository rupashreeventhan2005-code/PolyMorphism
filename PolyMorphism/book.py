class Books:
    def __init__(self,prices):
        self.prices=prices
    
    def __add__(self,other):
        return self.prices + other.prices

b1=Books(200)
b2=Books(150)
print("Total price:",b1+b2)