class Vehicle:
    def start(self):
        print("Vehicle starting")
class car(Vehicle):
    def start(self):
        print("Car engine is starting")
 
v=Vehicle()
c=car()

v.start()
c.start()