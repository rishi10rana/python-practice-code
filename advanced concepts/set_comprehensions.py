
''' Ternary Statement '''

# a = 11
# print("even") if a%2 == 0 else print("odd")


''' List, Dictionary and set comprehension '''
# all of these comprehension are used to create list, dictionary and set. but you dont have to use multiple lines of codes for loops and if-else statements

# 1-20 ek bich jitna even no hai unki list create karo

'''
list = []
for i in range(1, 21):
    if i%2 == 0:
        list.append(i)
print(list)
'''

# to convert whole code in single line
# variable loop condition
list = [i for i in range(1,21) if i%2==0]
print(list)


# dictionary comprehensions
dict1 = {i: i*i for i in range(1,11)}
print(dict1)


# set comprehension
set1 = {i*i for i in range(1,11) if i%2==0}
print(set1)