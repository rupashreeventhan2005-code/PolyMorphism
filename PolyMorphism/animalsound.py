class Dog:
    def sound(self):
        print("Dog is Barking")
class cat:
    def sound(self):
        print("Cat Meows")
def make_sound(obj):
    obj.sound()

d=Dog()
c=cat()

make_sound(d)
make_sound(c)