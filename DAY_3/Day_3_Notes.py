#   Boolean Data types are either True or False
print(True)
print(False)
print(type(True))
print(type(False))

#   Assignment Operators are used to assign values to variables
#   = means to store a value in a certain variable (assigning a value)
first_name='Josh'   #   stores value 'Josh' inside first_name variable
print(first_name)   #   displays stored value

# Arithmetic Operations in Python
# Integers
print('Addition: ', 1+2) #   3
print('Subtraction: ', 2-1) #   1
print('Multiplication: ', 2*3) #   6
print('Division: ', 7/2) #   2.0 (div gives float)
print('Div no remainder: ', 7//2)    #  3
print('modulus: ', 3%2) #   1, gives remainder after div
print('exponentiation: ', 2**3)    #   8, (2*2*2)

# Floats
print('Floating Point Number, PI', 3.14)
print('Floating Point Number, gravity', 9.81)

# Complex Numbers
print('Complex Number: ', 1+1j)
print('Multiplying complex numbers: ', (1+1j)*(1-1j))

# Declaring Variables
# Do not make them single characters, as it will confuse programs
apples=3    #   Apples is variable name, 3 is the integer
bananas=2   #   Bananas name, 2 integer.

# Arithmetic Operations and assigning result to a variable
total=apples+bananas    #   Normally would use sum but sum is a built in function
diff=apples-bananas
product=apples*bananas
division=apples/bananas
remainder=apples%bananas
floor_division=apples//bananas
exponential=apples**bananas
print(total)    #   LABEL YOUR RESULTS SO YOU KNOW WHERE IT COMES FROM
print('apples + bananas= ', total)
print('apples - bananas= ', diff)
print('apples * bananas', product)
print('apples / bananas', division)
print('apples % bananas= ', remainder)
print('apples // bananas= ', floor_division)
print('apples ** bananas= ', exponential)
print('== Addition, Subtraction, Multiplication, Division, Modulus ==')

# Calculating Area of a Circle
radius=10   # Radius of a Circle
area_of_circle=3.14*radius**2   # ** means exponent
print('Area of a Circle: ', area_of_circle)

# Area of a Rectangle
length=10
width=20
area_of_rectangle=length*width
print('Area of a Rectangle: ', area_of_rectangle)

# Weight of an Object
mass=75
gravity=9.81
weight=mass*gravity
print(weight, 'N')  # Adding the symbol after the value adds a unit to the weight

# Density of a Liquid
mass=75 # in Kg
volume=0.075  # Per cubic meter
density=mass/volume # 1000 Kg/m^3
print(density, 'Kg/m^3')  # Add unit to density

# Comparison Operators: Give Boolean as result
print(3>2)  # Greater Than
print(3>=2) # Greater or Equal
print(3<2)  # Less Than
print(2<3) 
print(2<=3) # Less or Equal
print(3==2) # Equal
print(3!=2) # Not Equal
print(len('mango')==len('avocado')) # Compare length of words
print(len('mango')!=len('avocado'))
print(len('mango')<len('avocado'))
print(len('milk') != len('meat'))
print(len('milk') == len('meat'))
print(len('tomato') == len('potato'))
print(len('python') > len('dragon'))

# Can also use: IS, IS NOT, IN, or NOT IN
print('1 is 1', 1 is 1)
print('1 is not 2', 1 is not 2)
print('J in Josh', 'J' in 'Josh')
print('B not in Josh', 'B' not in 'Josh')
print('coding in coding for all', 'coding' in 'coding for all')
print('4 is 2**2:', 4 is 2**2)

# LOGICAL OPERATORS: "and", "or", and "not"
print('True and True: ', True and True) # True because both are
print('True or False: ', True or False) # True because first is
print(not True) # Negates True and turns to False
print(not False) # Is not True, therefore returns True
print(not not True) # I hate double negatives. Returns True.
print(not not False) # Cancels out, returns False.