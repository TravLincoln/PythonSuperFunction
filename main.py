# super() = Function used in a child class to call methods from a parent class(superclass).
#           Allows you to extend the functionality of the inherited methods

class Shape:
    def __init__(self, color, is_filled):
        self.color = color
        self.is_filled = is_filled

    def describe(self):
        print(f"It is {self.color} and {'filled' if self.is_filled else 'not filled'}")


# Circle class will inherit the parent class Shape
class Circle(Shape):
    def __init__(self, color, is_filled, radius):

        # use the super() function to inherit methods and properties of parent class
        super().__init__(color, is_filled)
        self.radius = radius

    def describe(self):
        # use the super() function to extend the functionality of that method
        super().describe()
        print(f"It is a circle with an area of {3.14 * self.radius **2}cm^2")


class Square(Shape):
    def __init__(self, color, is_filled, width):
        super().__init__(color, is_filled)
        self.width = width

    def describe(self):
        super().describe()
        print(f"It is a square with an area of {self.width**2}cm^2")


class Triangle(Shape):
    def __init__(self, color, is_filled, width, height):
        super().__init__(color, is_filled)
        self.width = width
        self.height = height

    def describe(self):
        super().describe()
        print(f"It is a triangle with an area of {self.width * self.height / 2}cm^2")


circle = Circle("red", True, 5)
square = Square("green", False, width=6)
triangle = Triangle("blue", True, 7, 8)

triangle.describe()