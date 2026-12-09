class Point:
    def __init__(self , X ,Y):
        self.X = X
        self.Y = Y
    def sum(self,p):
        return Point((self.X + p.X), (self.Y + p.Y))
    
    def print_point(self):
        print(f"X is {self.X} and  Y is {self.Y}")
    
    
p1 = Point(6,7)
p2 = Point(6,8)

p = p1.sum(p2)
p.print_point()
