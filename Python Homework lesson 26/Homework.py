class Circle:
    def __init__(self, radius):
        self.radius = radius

    def Area(self):
        return 3.14 * self.radius * self.radius

    def Perimeter(self):
        return 2 * 3.14 * self.radius

radius = float(input("Enter the radius: "))

myCircle = Circle(radius)

print("Area =", myCircle.Area())
print("Perimeter =", myCircle.Perimeter())