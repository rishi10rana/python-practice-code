''' List Based Questions'''

# 1. print +ve and -ve elements of list
# phela +ve fhir -ve
'''
l = [-45, 67, 12, -68, -69, 34]
print("+ve elements are:")
for i in l:
    if i >= 0:
        print(i)

print("-ve elements are:")
for i in l:
    if i < 0:
        print(i)

'''

#2. means of list elements
l = [12, 435, 67, 89, 23, 25, 69]
len = len(l)
sum = 0
for i in l:
    sum = sum + i

avg = sum / len
print(avg)


#3. find the greatest element and its index too
