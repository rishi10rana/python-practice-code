# lambda function are used with map , filter

# map is used for applying a function to multiple items
# takes a list (or any sequence)
# applies the same fucntion to every item in that list
# gives 

# i want to square each element

'''
a = [1,2,3,4,5]
result = map(lambda x: x**2, a) # it returns a map object we need to convert it to list
print(result)
print(list(result))
'''

'''
a = [10,20,30,40,50]

def square(x):
    return x**2
result = map(square, a)
print(list(result))
'''

''' Filter '''
# filter is used to filter out the stuff from a list (or other sequence)
# takses list and checks each item using a function(a test)
# it keeps only the items that pass the test (i.e return true)

# filter even nos from list

def even(x):
    if x%2 == 0:
        return True
    else:
        return False

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
result = filter(even, numbers) # works on true or false
# it returns a filter object so convert it to list
print(result)
print(list(result))


# filter odd no from list
l = [1,2,3,4,5,6,7,8,9,10,11]
result1 = filter(lambda x: True if x%2==1 else False, l)
print(list(result1))
