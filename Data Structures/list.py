""" list """
# lists are mutable means values in them can be changed
# can store duplicates
# list can store multiple data types in list can even store function
# list maintain the sequence of elements as they are inserted
# list have indexing

# list has slicing and indexing like strings

a = "hello"
print(a[1])
print(a[0:2])


# creating list
# a = [12, 13, 14, 15, 16, 12, 12, 34.5, True, print("Rana"), "rishi"]

a = [12, 13, 14, 15, 16, 12, 12, 34.5, True,"rishi"]

# the function we passed inside will run automatically

# accessing individal elements of list
print(a[7])
print(a[9])
print(a[-1])

# slicing
print(a[0:5:])

'''
# list traversing 
# 1st way using index
for i in range(len(a)):
    print(a[i])

# 2nd directly on value
for i in a:
    print(i)

'''


# list methods
# method is a function which is defined inside a class.

# to list all methods , fucntions andother magic , dunder methods of list
# print(dir(list))

# to find expalanation of what fucntion in list
# help(list)


l = [1,2,2,3,4,5]

# append() method: will add the element at end
l.append(6)
l.append(7)
print(l)

# insert() : to insert a element at any specified index all other element are shifted one place forward (index, new_element)
l.insert(1, 1012)
print(l)

# extend() : to add another list at end of already exisiting list
l.extend(["Rishi", "Dit", "Manipal Public School"])
print(l)

# remove() : to remove the first occurance of an element
l.remove(2)
print(l)
# l.remove(11) # as not exist in list so gives error

# pop() : to remove the specified index element and store it
popped_item = l.pop(1)
print(popped_item)
print(l)

# index() : to find the index of an element first occurance
list1 = [1,2,2,3,4,2,6]
index = list1.index(2)
print(index)

# count() : to count occuranceof an element
count_2 = list1.count(2)
print(count_2)

# sort() : to sort the list in ascending order
numbers = [101,70,4,50,1,46]
numbers.sort()
print(numbers)
# to sort in descending order
numbers.sort(reverse=True)
print(numbers)


# copy() : to create the copy of a list
new_copied_numbers_list = numbers.copy()
print(new_copied_numbers_list)

# clear() : to remove all elements from the list
new_copied_numbers_list.clear()
print(new_copied_numbers_list)


# as the list is mutable we can change the value of an index
print(numbers)
print(numbers[0])
numbers[0] = "Rishi" # mutable
print(numbers[0])
print(numbers)