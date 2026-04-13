""" Attributes and Methods in Class"""

# Instance - means an object or location of an object

# Attributes and Methods have types in Classes
# Attributes are variables created inside classes.

# Class Attribute = a normal variable created inside a class. 

# Instance attribute = a attribute created using an instance like self.name, selfage etc. 
# it is known as instance attribute.


# Types of Methods:

# Instance Methods - an instance methoddworks with instance (object) of the class.
# This methods can access and modify instance attributes

# Class Methods - This method work with the class itself it will not target the instance(object). 
# we have to use @classmethod decorator for creating the class method and it takes cls as their parameter

# A Decorator is like decoration which identify or give special meaning to something.


# Static Method = This method does'nt access class or instance directly. it uses a decorator @staticmethod.
# it just acts like a regular function placed inside a class

class Animal:
    # Normal Class Attribute
    name = "lion"

    # Constructor
    # self target the object instance (object ki location)
    def __init__(self, age):
        # Instance Attribute
        self.age = age 
    
    # Instance Methods
    def show(self):
        print(f"You age is: {self.age}")

    # Class Method
    # cls - targets class location
    @classmethod
    def hello(cls):
        print("This is a Class Method")

    # Static Method
    @staticmethod
    def static_method1():
        print("This is a static method")


# Created an object of Animal Class
obj1 = Animal(20)

# to call an instance method
obj1.show()

# to call an class method we can also use an object to call it
Animal(100).hello()
obj1.hello()

# to call a static function we also use an object
obj1.static_method1()


# Now we will study four pillars OOPS
'''
1. Abstraction
2. Encapsulation
3. Inheritance
4. Polymorphism
'''

