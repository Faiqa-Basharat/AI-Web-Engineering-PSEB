class Rectangle:
    def __init__(self, width, length):
        self.width = width
        self.length = length

    def area(self):
        return self.width * self.length
    def perimeter(self):
        return 2 * (self.width + self.length)
    def is_square(self):
        return (self.width == self.length)
rectangle1 = Rectangle(5, 10)
rectangle2 = Rectangle(10, 10)
print(rectangle1.area())
print(rectangle1.perimeter())
print(rectangle1.is_square())
print(rectangle2.area())
print(rectangle2.perimeter())
print(rectangle2.is_square())