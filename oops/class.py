class Employee:
    company = "HP"
    def get_salary(self):#  self is a way to refering the object the class which is being created
        return 34000
    
    
e = Employee() # An object of class employee is created
print(e.get_salary()) #  get_salary function is called
print(e.company)  