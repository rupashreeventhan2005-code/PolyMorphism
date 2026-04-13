class Person:
    def details(self):
        print("Peson details")
class Employee(Person):
    def details(self):
        print("Employee details")
class Manager(Employee):
    def details(self):
        print("Manager Details")

p=Person()
e=Employee()
m=Manager()

p.details()
e.details()
m.details()
