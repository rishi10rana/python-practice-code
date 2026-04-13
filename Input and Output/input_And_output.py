# to give output to terminal
print("How are you")
print(12)

name = "Rishi"
age = "21"

print(name)
print(name, age)

# Strings and Variables together
print("hello my name is",name, "and my age is", age)

# formated string
# curly braces ke andar khuch variable ya 
# evaulation something khuch to computation hori
print(f"my name is {name} and my age is {age}")



""" Input Statements"""
# agar value store nahi kari to garbage memory mei jaata
# input("hello what is your age: ")

# by default input takes input as string format
age = input("hello what is your age: ")
print(age)

# to take input and convert it in int before storing
age = int(input("hello what is your age: "))
print(age)
print(type(age))
