'''Function : Block of code which can be executed whenever we want'''
# a block of reusable code

# an in-built function is being called
# print("hello how are you")

# ex - input(), print(), length()

# how to create a user defined function
# def means define 'defination of function'
# follow indentation
def hello():
    print("this is a hello function so i am doing hello")


# to call function
hello()

# function parameters and arguments
# parameters: variables defined in signature of function (inside paranthesis)
def sum(a, b):
    print(f"The sum of your number is: {a+b}")


# postional arguments : values which are passed in a function while calling
sum(12, 12)
sum(45, 45) # reuse same code


# Example
def func1(name, age):
    print(f"Your name is {name} and your age is {age}")

func1("rishi", 21)
# these are keyword arguments example
func1(age = 21, name = "rishi") # can pass arguments in any order


# default parameters agar inki value nahi di too
# default value use ki jaati uski jo defined hai
def func2(a = 100, b = 40):
    print(f"The sum is : {a+b}")

# arguments
func2(12)
func2(12, 12)
func2()



# Question: check string is pallindrome or not
def check_pallindrome(str):
    rev = ""
    for i in range(len(str)-1, -1, -1):
        rev = rev + str[i]
    
    if(rev == str):
        print(f"Yes {str} is a Pallindrome")
    else:
        print(f"{str} is not a Pallindrome")

check_pallindrome("naman")
check_pallindrome("cursor")



# Return in Function
def hello1():
    print("hello how are you?")
    return "I am fine."

print(hello1())
