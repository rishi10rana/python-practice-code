''' Abstraction '''

# Abstraction does not exist in python but we can achieve it using a library we will see what is a library later.

# Abstraction is used to simplifying complex systems by focusing on essential features and hiding unnecessary details.

# it is used to define a common interface for different subclasses.

# when we want to setup some rules we use abstraction

# in abstract class we define abstract methods which are the methods without any implementation
# when any other subclass inherits this absrtact class then that class to allow the object creation for that subclass
# that subclass need to override this abstract methods and provide their implementation
# without doing above task we will not able to intiate the object of that subclass

from abc import ABC, abstractmethod

class abstract(ABC): # an abstract class
    # it has some abstract methods
    @abstractmethod
    def perimeter(self):
        pass
    
    @abstractmethod
    def area(self):
        pass

# sub classes
# these subclass need to override the abstract methods
class Square(abstract):
    def __init__(self, side):
        self.side = side

    def perimeter(self):
        peri = 4 * self.side
        print(f"The perimeter of square is {peri}")

    def area(self):
        a = self.side * self.side
        print(f"The area of square is {a}")

class Circle(abstract):
    def __init__(self, radius):
        self.radius = radius

    def perimeter(self):
        peri = 2 * 3.14 * self.radius
        print(f"The perimeter of circle is {peri}")

    def area(self):
        a = 3.14 * self.radius * self.radius
        print(f"The area of circle is {a}")

# instance
circle1 = Circle(7)
circle1.perimeter()
circle1.area()

square1 = Square(2)
square1.perimeter()
square1.area()


