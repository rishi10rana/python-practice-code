''' Dunder Methods in Python OOPs '''

# Dunder means double underscore
# Dunder methods are special methods in python that start and end with double underscores like 
# __init__, __str__, __add__ , etc.
# They automatically get called when you perform certainaction on an object.
# like the __init__ intializing constructure automatically gets called when we create an object of a class

# they help you customize the behaviourof your class.
# they make your class objects behave like built-in data types(like strings, list, etc)


# they define the working or structure of object

# dunder methods
"""
__init__()
__str__()
__add__()
__sub__()
and many more are their...
"""


'''
class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # this dundar method gets called when we try to print the object itself
    # by default printing the object will give its address
    # but this function will return the data that when the object is printed
    def __str__(self):
        return f"hello how are you and your name is {self.name}"
    

    # this dundar method is accepts two objects and is used to define the output when we try to add two objects of this class
    def __add__(self, other):
        return f"your sum of ages are {self.age + other.age}"

obj1 = Animal("Lion", 12)
obj2 = Animal("dolphin", 14)

# printing the object
print(obj1)
# printing the addition of two objects
print(obj1 + obj2)

'''


# Example 2

class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # we can also use this dunder method in this way to handle the addition of mutliple objects
    def __add__(self, other):
        # unpack the tuple received in other
        sum = 0
        for i in other:
            sum = sum + i.age
        return f"the sum of the ages of all the passed objects is {self.age + sum}"
    
    # similar function which is automatically called if we try to subtract objects
    def __sub__(self, other):
        return f"the subtraction of two objects are {self.age - other.age}"

obj1 = Animal("Lion", 12)
obj2 = Animal("dolphin", 14)
obj3 = Animal("dog", 6)

# to print the addition of muliple objects
# we can pass the other object in form of multiple tuples
print(obj1 + (obj2, obj3))

# subtracing two objects
print(obj1 - obj2)

# 9:19:03