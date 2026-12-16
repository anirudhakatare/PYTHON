class Person :
    
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def get_info(self) :
        return (self.name,self.age)




p = Person("Anirudha katare",19)       


print(p.get_info()) 
        