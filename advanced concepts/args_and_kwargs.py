''' *args and **kwargs'''

# for making the decorator with arguments it is tough for this we use *args, **kwargs

# *args are used to accept multiple argumetns in tuple format

'''
def addition(a, b):
    print(a + b)

addition(12,12)
'''

# *args becomes here a tuple

'''
def addition(*args):
    sum = 0
    for num in args:
        sum = sum + num
    print(sum)

# addition(12, 12, 50, 60)
'''



# normal keyword arguments
def multiply(a, b, c):
    print(f"multiplied: {a * b * c}")

multiply(c = 100, a = 2, b =3)


# **kargs are used to capture multiple keyword argument and store key and value in form of dictionary

'''
def addition(**kwargs):
    print(kwargs)

addition(b = 56, c = 78, a = 12)
'''

def information(**kwargs):
    print("Your Infomartion is :")
    for i in kwargs:
        print(f"{i} : {kwargs[i]}")

information(name = 'Rishi Rana', age = 21, designation = "SDE III")




 