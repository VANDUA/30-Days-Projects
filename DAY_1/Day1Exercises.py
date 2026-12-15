# DAY 1 EXERCISES
# Exercise 1: check python version
from platform import python_version
print(python_version()) # Check Python Version

#Exercise 2: Operations in Python
print(3+4) # Addition
print(3-4) # Subtraction
print(3*4) # Multiplication
print(3%4) # Modulus
print(3/4) # Division
print(3**4) # Exponential
print(3//4) # Floor Division

#Exercise 3: Write strings in Python
print('Josh', 'V', 'USA', "I am enjoying 30 Days of Python") # String

#Exercise 4: Check data types
print(type(10)) # int
print(type(9.8)) # float
print(type(3.14)) # float
print(type(4-4j)) # complex number
print(type(('Josh', 'python', 'USA'))) # tuple
print (type("Josh")) # string
print(type('V')) # string
print(type('USA')) # string

# Exercise Level 3
print(type(22)) # integer
print(type(6.89)) # float
print(type(9+2j)) # complex number
print(type('Milo')) # string
print(type(True)) # boolean
print(type(False)) # boolean

import math
p1=[2, 3]
p2=[10, 8]
distance=math.dist(p1, p2)
print(distance) # Euclidean distance between points p1 and p2