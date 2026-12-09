class Animal: #this is an parent class
    def __init__(self , name):
        self.name = name #this created the instance variable
    def speak(self):
        print("name you entered is " +self.name)
        print("Generic animal sound")
        
        
class Dog(Animal): # this is an child class
    def speak(self):
        super().speak()
        print("Woof")


# a = Animal("Dog")
# a.speak()

d = Dog("somethig")
d.speak()