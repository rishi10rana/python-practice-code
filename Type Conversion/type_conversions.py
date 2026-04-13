""" Type Conversions"""

# ek type se dusra type mei convert karna
# type conversion fucntions
'''
int(), float(), str(), bool(), complex()
'''

# int to string
a = 12 
a = str(a)
print(type(a))
print(a)

# string to int
b = "100"
b = int(b)
print(type(b))

# Error
# st = "abc"
# st = int(st)
# print(type(st))

# conversion to bool
var1 = 12
print(bool(var1)) # True

var2 = "hello"
print(bool(var2)) # True

var3 = 0
print(bool(var3)) # True

# their are some truthy values and some false values
# falsey values (total = 7): false, 0, 0.0, "", [], (),{}


# Type Conversion
# Explicit conversion - done by using type conversion functions


# implicit - conversions done by python compiler itself
a = 12
print(a/3) # as fraction so float


# we have more explicit type conversion fucntions
# list(), set(), tuple(), dict()