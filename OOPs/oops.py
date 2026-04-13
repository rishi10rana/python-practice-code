'''OOPs - Object Oriented Programming'''

"""
Note: 
OOPs is more heavily and nicely used in compiled langauges like c++ , java.

Interpreted languages like python , javascript use less OOPs
"""



# Adding two numbers
# Imperative Approacj
# a = 100
# b = 50
# print(a+b)

# Functional Approach
# def addition(a, b):
#     return a+b

# print(addition(12, 12))
# print(addition(45, 45))


# Their is an another concept Object Oriented Appoach.
# Based on Objects which stores data.
# it makes code reusable , provide security, helps in management system, code managebility


# Classes
# a blueprint or template for creating object
# use class name capital at start

# inside class we can have attributes and methods
# variables defined inside are called attributes.
# functions inside class are called methods
# a classis intialized when the python file is run

# classes requirement specify karta in its blueprintlike kya kya chahiye
# then hum us class ke liya objects banate jo us requirements ko fulfill karte


class Factory:
    # attribute
    a = 12

    # method
    def hello(self):
        print("hello how are you.")


    # a constructor is a method which runs automatically when a class object in created
    # Also Called DunDar Methods
    # The Constructor will target the object location who has called it
    
    
    # this line will run jab class pheli bar jab
    # code run hoga tab iniailized hogi
    # print("hi am i getting initialized")


Factory() # call the factory class

# use the factory class to access class attributes and functions
print(Factory().a)
Factory().hello()


# creating an object of factory class
# objects are instance of class (class ke bacche hota hai)
# jo powers class ke pass hai wo sab powers object ke pass hai
obj = Factory()

# to access an attribute and method through object
print(obj.a)
obj.hello()

obj2 = Factory()
obj3 = Factory()