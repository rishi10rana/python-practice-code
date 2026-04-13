''' Types of Inheritance'''
# Single Inheritance 


# Multiple Inheritance - when one child class inherits multiple parent class
'''
class Animal:
    name1 = "lion"

    # Constructor
    def __init__(self, name):
        pass

class Human:
    name2 = "rishi rana"

    # Constructor
    def __init__(self, name, age):
        pass

# this class inheriting multiple classes
class Robots(Animal, Human):
    name3 = "charlie123"

# child class instance
# obj = Robots()
# print(obj.name1)
# print(obj.name2)
# print(obj.name3)

# Robot class order mei phela Animal class ko inherit kar rahi phir Human
# means Robot class phela Animal class ke constructor ko use kar raha hoga
# jo first class ko humne inherit kiya hai usi ka constructor function inherit kiya jayega
# This is called Method Resolution Order(MRO) followed by pthon 
obj = Robots("Jessica")

'''


# Multi Level Inheritance
# B class inherits A class
# C class inherits B class
# Grandparent Class -> Parent CLass -> Child Class
# the attributes and methods are passed on through all the classes.


# super() refers/targets the parent class
'''
class Factory: # Grandparent Class
    def __init__(self, material, zips):
        self.material = material
        self.zips = zips

class BhopalFactory(Factory): # Parent Class
    def __init__(self, material, zips, color):
        super().__init__(material, zips)
        self.color = color

class PuneFactory(BhopalFactory): # Child Class
    def __init__(self, material, zips, color, pockets):
        super().__init__(material, zips, color)
        self.pockets = pockets

obj1 = PuneFactory("Cotton", 3, "Navy Purple", 2)

'''



# Hierarichal Inheritance
# ek parent class ko multiple child classes inherit kar rahi hoti hai

class Vehicle: # Parent Class
    # Constructor
    def __init__(self, vehicle_type, price):
        self.vehicle_type = vehicle_type
        self.price = price

    # Instance Method
    def drive(self):
        print("I am driving this vehicle.")

    def start(self):
        print("I am starting this vechicle.")

class Car(Vehicle): # child class 1
    # Constructor
    def __init__(self, vehicle_type, price, car_name):
        super().__init__(vehicle_type, price)
        self.car_name =car_name
    
class Truck(Vehicle): # child class 2
    # Constructor
    def __init__(self, vehicle_type, price, truck_name):
        super().__init__(vehicle_type, price)
        self.truck_name = truck_name


# Creating Objects
car1 = Car("Car", 3000.0, "BMW M3")
car1.start()
car1.drive()

truck1 = Truck("Car", 3000.0, "Ashok Leyland")
truck1.start()
truck1.drive()