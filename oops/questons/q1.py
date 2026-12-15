class student:
    def deteail(self):
        name = str(input("Enter your name : "))
        age = int(input("Enter your age: "))
        branch = str(input("Enter your branch: "))
        
        print(f"WELCOME! {name}\n YOUR details are\nAge = {age}\nBranch = {branch} ")
        
        
        
s = student()

s.deteail()

