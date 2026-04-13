''' Lambda Fucntions '''
# A lambda fucntion is an anonymous, inine fucntion defined using lambda kkeyword
# it is use to perform single simple task that are used only once or temporarily 
# it can have multiple arguments but their will be only one expression

# used in data science panda and numphy

'''
def addition(a, b):
    print(a + b)

addition(12, 13)
'''

# do this task in single line
# will act like an object
addition = lambda a,b : a + b
print(addition(12, 13))

square = lambda x : x**2
print(square(6))

# if else in lambda using ternary statement
check_even = lambda x : "even" if x%2==0 else "odd"
print(check_even(11))