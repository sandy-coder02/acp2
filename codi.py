class Rectangle:
    
    # constructor
    def __init__(self, length, width):
        self.length = length
        self.width = width

    # method to calculate area
    def area(self):
        return self.length * self.width

    # method to calculate perimeter
    def perimeter(self):
        return 2 * (self.length + self.width)


# creating object
r1 = Rectangle(10, 5)

# calling methods
print("Area of Rectangle:", r1.area())
print("Perimeter of Rectangle:", r1.perimeter())