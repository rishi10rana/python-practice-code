''' Polymorphism : means methods and interfaces exisiting indifferent forms'''

# it allows the same interface or method name to behave differently depending on the object or context.

# same name having many different form
# and different work

'''
def show():
    print("This is me rishi rana.")

# python will override the function with same name or even if same name different parameter but still python will override the function
def show():
    print("This is me batman.")

show()
'''

# in python we can achieve polymorphism using 2 ways
# in compile time lanaguages their are 3 ways
# but python does not support method overloading


# Polymorphism Way : 1
# This is Method Overriding
'''
class Animal:
    # instance method
    def show(self):
        print("hello i am an animal.")

class Human(Animal):
    # here the show() function of parent class is overrided
    def show(self):
        print("i am a human.")

obj1 = Human()
obj1.show()
'''

# Python does not support method overloading
# as it will simply override methods with same name or even samname different paramters
'''
class Animal:
    # instance method
    def show(self):
        print("hello i am an animal.")

    # This will override previous show()
    def show(self, name):
        print(f"hello i am {name}")

class Human(Animal):
    # here the show() function of parent class is overrided
    def show(self):
        print("i am a human.")

obj1 = Human()
obj1.show()

obj2 = Animal()
obj2.show("Cat")
'''


# Duck Typing
# Pyhton philosphy : "if it walks like a duck and quacks like a duck, it must be a duck"

# multiple different classes can have same method name but each method work will be different
class Animal:
    def show(self):
        print("I am showing.")

class Human:
    def show(self):
        print("hello I am also showing.")

obj1 = Animal()
obj2 = Human()

obj1.show()
obj2.show()