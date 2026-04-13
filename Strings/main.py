
'''
class A:
    def func1(self):
        print("this is level first class")

class B(A):
    def func2(self):
        print("this is level second class")

class C(B):
    def func3(self):
        print("this is level third class")

# objA = A()
# objA.func1()

# objB = B()
# objB.func2()

objC = C()
objC.func3()
objC.func1()
objC.func2()
'''

# s1 = "rishi"
# print(s1)
# print(len(s1))
# print(s1[-1:-(len(s1)+1):-1])
# print(s1[::-1])

str = "hello my name is rishi rana"
list1 = str.split(" ")
result = ""
for i in range(len(list1)):
    word = list1[i]
    if(i == len(list1)-1):
        result = result +  word[::-1]
    else:
        result = result + word[::-1] + " "


print(result)    