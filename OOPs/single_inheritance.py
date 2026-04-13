''' Inheritance : means inheriting the property or possession of a parent class to comes to its child class'''

# Inheritance works b/w classes.
# it allows a child class to inherit the properties and behaviours (attributes and methods) from another class (parent class)

# Benefits: Code Reusability, Organized Structure, Easy to maintain and extend code



# Example 1 : Single Inheritance

'''
class Parent: # Parent Class, Super Class
    a = "I am a class attribute inside Parent Class."
    def hello(self):
        print("i am a method mentioned inside Parent Class.")


# This subclass takes parameter which is it inherits another class
class Child(Parent): # Child Class, Sub Class
    pass


# can access all attributes and methods of Parent Class
obj = Parent()
print(obj.a)

obj2 = Child()
# this subclass instance all has powers to access parent class members (attr and methods)
obj2.hello()
'''



# Example 2 : Single Inheritance
# a constructor function created inside a parent class, and if this parent class is inherited by a child class then
# this constructor can also be used/work by child class

class Animal:
    # Constructor
    def __init__(self, name):
        # instance attribute
        self.name = name

    def show(self):
        print(f"Hello your name is {self.name}")

# This human class will also inherit the constructor and use it as its own
class Human(Animal):
    # Cosntructor
    def __init__(self, name, age):
        super().__init__(name) # this will also call parent class constructor
        self.age = age

    # This is a concept of polymorphism. (function overriding)
    def show(self):
        print(f"Hello your name is {self.name}, {self.age}")

# Instance of Human Class
# This human class objectcreation will require a name parameter 
'''
person1 = Human("Rishi Rana")
person1.show()

animal1 = Animal("Cat")
animal1.show()
'''

# if Human class want to have more other instance varible
# then it will need to define its on initializaing construstructor
# but the child class can use super() fucntion to refer to parent class 
# then he can pass value to parent class constructor to initialize the 
# the instance attributes defined over their.

animal1 = Animal("lion")
animal1.show()

person1 = Human("rishi", 21)
person1.show()