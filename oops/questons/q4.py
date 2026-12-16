class person:
    def get_info(self):
        name = str(input("enter your name: "))
        age = int(input("what is your age: "))
        return (name ,age)
        
class student(person):
    def get_info (self):
        name , age = super().get_info()
        Roll_number = input("What is your roll no : ")
        Branch = input("Entareyour branch")
        return(name,age,Roll_number,Branch)
        



s = student()

print(s.get_info())
        