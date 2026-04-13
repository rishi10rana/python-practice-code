''' Encapsulation in Python'''

# as we know a child class which inherits a parent class is able to access all attributes and methods (properties) of parent class

# we need but some security and privacy
# for this encapsulation helps us


# see here my object is able to access all properties of the class
# now i want to restrict these access

'''
class Factory:
    # attribute
    a = "dehradun"

    # instance method
    def show(self):
        print("hello i am pune factory")

obj = Factory()
obj.a = "lucknow" # can chnage values not safe
print(obj.a)
obj.show()
'''

# Encapsulation means putting data (variables) and code (functions) together in one place - inside class.
# it also means hiding the internal details of how things work, and only showing what is needed
# it keeps data safefrom being changed
# it makes code clean and easy to use
# it gives control over what others can access or change


# Access Modifiers
# in python to restrict access of memebers of a class we have access modifiers

# three types of access modifiers:
# 1. public access: by default every attribute and methods we have created are public means the inherited class and objects can access them no matter what

# 2. protected access : we can give protected access to attributes and methods by writing _ in front of their name the protected access will not restrict the actual access to that memeber but it just use as a naming convention to tell the developer

# 3. Private Access: a private variable or method means that it cannot be accessed from outside the class - only from inside the class where it is defined it can be accessed.
# use two __ before the name to make it private

'''
class Factory:
    # attribute
    a = "dehradun"

    # protected attribute
    _b = "rishi"

    # private attribute
    __c = "be a good man"

    # create a normal instance method to access and print the value of private number from inside class
    def show_data(self):
        print(f"Printing the value of private attribute __c : {Factory.__c}")

    # protected method
    def _whichCity(self):
        print("Bhopal")

    # private method
    def __show3(self):
        print("this is a private method")

    # instance method
    def show(self):
        print("hello i am pune factory")

# super() function refers to the parent class
class Bhopal(Factory):
    def show2(self):
        print(super().a)


obj1 = Bhopal()
obj1.show2()

# still can access protected members
print(obj1._b)
obj1._whichCity()


# we cant access or inherit the private members of a class
# print(obj1.__c)
# obj1.__show3()

# using an instance method to print the private variable value
obj1.show_data()
'''



# Simple Example of Encapsulation and Access Modifiers

class Demo:
    def __init__(self):
        self.name = "Public Member" # Public
        self._age = 21              # Protected
        self.__salary = 50000       # private

    def show(self):
        print("Inside the class: ")
        print("Public:", self.name)
        print("Protected:", self._age)
        print("Private:", self.__salary)

obj1 = Demo()
# can access this method as it is public
obj1.show()

# can access an objects public or protected members
print(obj1.name)
print(obj1._age)

# but cant access the objects private members
# print(obj1.__salary) # will not work