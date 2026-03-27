import math

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * (self.radius ** 2)
    
    def perimeter(self):
        return 2 * math.pi * self.radius
    
try:
    radius = float(input("Enter the radius:"))
    circle = Circle(radius)
    print("Area", circle.area())
    print("Perimeter", circle.perimeter())
except ValueError:
    print("Please print a valid number")