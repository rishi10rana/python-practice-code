''' Modules and Libraries '''

# modules can contain fucntion, variables and classes that we can use 

# importing a whole module(another python file) here
# import maths
# print(maths.addition(120, 22))

# import a specific function
# from maths import addition
# print(addition(120, 22))


# some example already existing modules in python
# import math
# import random
# import datetime




# a package is a folder that contain one or more python modules
from PackageFolder1 import moduleA, moduleB

moduleA.A()
moduleB.B()


# package ke andar ek aur folder mei subpackage hai waha se modules import kar rahe
from PackageFolder2.SubPackage1 import moduleC

moduleC.C()


# their also exist many third party modules and packageslike matplotlib, pandas, numphy

# 10:03:50