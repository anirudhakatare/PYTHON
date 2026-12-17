class Employee :
    def __init__(self,name,age,salary):
        self.name = name
        self.age = age
        self.salary = salary
        
    def display_employee(self):
        return(self.name,self.age,self.salary)
    
class Manager(Employee):
    def __init__(self,name ,age,salary,department):
        super().__init__(name,age,salary)
        self.name = name
        self.age = age
        self.salary = salary
        self.department = department
    def display_manager(self):
        return (print(f"Name: {self.name}\nAge: {self.age}\nSalary: {self.salary}\ndepartment: {self.department}"))
    
    
    
    
m = Manager("Anirudha",19,50000,"AIML")

m.display_manager()

