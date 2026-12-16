# Variables in Python
first_name='Josh'
last_name='V'
country='USA'
city='DC'
age=26
is_married=True
skills=['Python', 'JavaScript', 'Rust']
person_info={
    'firstname':'Josh',
    'lastname':'V',
    'country':'USA',
    'city':'DC'
}

# Printing Stored Variables
print('First Name:', first_name)
print('Last Name:', last_name)
print('Country:', country)
print('City:', city)
print('Age:', age)
print('Married:', is_married)
print('Skills:', skills)
print('Person Information:', person_info)

# Declaring Multiple Variables in One Line
first_name, last_name, country, city, age, is_married = 'Josh', 'V', 'USA', 'DC', 26, True

print('First Name:', first_name)
print('Last Name:', last_name)
print('Country:', country)
print('City:', city)
print('Age:', age)
print('Married:', is_married)

# User Input
first_name=input('what is your name? ')
age=input('how old are you? ')
print(first_name)
print(age)

# Checking Data Types & Casting
# Declare variables with different data types
first_name='Josh' # string
last_name='V' # string
country='USA' # string
city='DC' # string
age='26' # integer

# Printing out tpes

print(type('Josh'))
print(type(first_name))
print(type(10))
print(type(3.14))
print(type(1+2j))
print(type(True))
print(type([1, 2, 3, 4]))
print(type({'name': 'Josh'}))
print(type((1,2)))
print(type(zip([1,2],[3,4])))

# CASTING: CONVERTING ONE DATA TYPE TO ANOTHER
# int to float
num_int=40
print('num_int',num_int)    # 40
num_float=float(num_int)
print('num_float:',num_float)   # 40.0

# float to int
gravity=10.66
print(int(gravity))    # 10

# int to str
num_int=4
print(num_int)  # 4
num_str=str(num_int)
print(num_str)  # '4'

# str to int or float
num_str='3.1'
num_float=float(num_str)    # Convert str to float first
num_int=int(num_float)  # Then convert float to int (like a flow chart)
print('num_int',int(float(num_str)))   # 3. Error in original lesson. Outdated? 
print('num_float',float(num_str))   # 3.14
num_int=int(num_float)
print('num_int',int(num_int))   # 3

# str to list
first_name='Josh'
print(first_name)   # 'Josh'
first_name_to_list=list(first_name)
print(first_name_to_list)   # [ 'J', 'O', 'S', 'H']