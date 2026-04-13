""" Constructor """
# a constructor is a method which runs automatically when a class object in created
# Also Called DunDar Methods
# The Constructor will target the object location who has called it

# two times __ likhna baad jo fucntions ke 
# suggestion milte they are called dundar methods

# pass: means doing nothing

class Factory:
    # attribute
    a = 12

    # method
    def hello(self):
        print("hello how are you.")

    # constructor
    # self target object location    
    # it initializes things here which we need to make bag by a company
    # self object ki location ko capture karta
    def __init__(self, material, zips, pockets):
        # means self location (object ki location) pe jo instance varibles hai
        # print(self) # to print each object location
        self.material = material
        self.zips = zips
        self.pockets = pockets

    # a class method which is also taking current object location which calls it
    def show(self):
        print(f"Your object details are {self.material}, {self.zips}, {self.pockets}")

# creating an object (an instance of class)
# so multiple objects can have their own details data (instance variables)
reebok = Factory("leather", "3", "2")
campus = Factory("Nylon", 3, 3)


# accessing each object instance varible 
print(reebok.pockets)
print(campus.pockets)

# accessing class methods from object , here object address will also be passed
reebok.show()
campus.show()

