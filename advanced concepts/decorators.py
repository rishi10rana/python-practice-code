# Decorators

# a decorator is a function that modifies another fucntion without changing its actual code.



'''
class Animal:
    # a decorator which allows a fucntion to be called without () it ise use to return a instance attribute value
    @property
    def show(self):
        print("hello how are you ?")

obj = Animal()
# obj.show()
obj.show

'''



# for creating a decorator you first have to create a decorator fucntion and then inside that we will create a wrapper

'''
def decorate(func):
    def wrapper():
        print("i will print myself before the fucntion.")
        func()
        print("i will print after the function.")
    return wrapper

@decorate
def hello():
    print("hello i am rishi rana.")

hello()
'''

'''
def decorator1(func): # decoarotr accepts the function
    def wrapper(a, b): # wrapper accepts the passed arguments
        print("The addition to your numbers are:")
        func(a, b)
        print("Thank you I hope you liked it.")
    return wrapper

@decorator1
def addition(a, b):
    sum = a + b
    print(f"The answer is {sum}")

addition(20, 20)

'''



# to accept multiple inputs inside the wrapper
# Use case of *args and **kargs in decorators

def decorator1(func):
    # now our decorator wrapper fucntion can accept any number of arguments or keyword arguments and will pass them back to original func()
    def wrapper(*args, **kwargs):
        print("The addition to your numbers are:")
        func(*args, **kwargs)
        print("Thank you I hope you liked it.")
    return wrapper

@decorator1
def addition(*args):
    sum = 0
    for i in args:
        sum = sum + i
    print(f"The answer is {sum}")

addition(20, 20, 100, 45) 