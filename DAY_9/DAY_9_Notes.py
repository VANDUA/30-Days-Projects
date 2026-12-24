# Day 9: Conditionals
# Conditionals are: if, else, elif

# IF: checks if a condition is true and to execute the block
first_name=input("What is your name? ")
if first_name == "Josh":
    print("accepted user")
# IF-ELSE adds a second scenario if not true
else:
    print("incorrect")

# IF-ELIF-ELSE: elif must be before else, provides a second true 
first_name=input("What is your name? ")
if first_name == "Josh":
    print("accepted user")
elif first_name == "Jon":
    print("other accepted user")
# IF-ELSE adds a second scenario if not true
else:
    print("incorrect")

# This process can be shorthanded as well
print("Accepted user") if first_name=="Josh" else print("Unkown User")

# Nested Conditions allow for secondary conditions/qualifiers
A=float(input("input number please "))
if A > 0:
    if A % 2 == 0:
        print("A is a positive and even integer")
    else:
        print("A is a positive number")
elif A==0:
    print("A is zero")
else:
    print("A is a negative number")

# The logical operator AND can be used to avoid nesting
a = 0
if a > 0 and a % 2 == 0:
        print('A is an even and positive integer')
elif a > 0 and a % 2 !=  0:
     print('A is a positive integer')
elif a == 0:
    print('A is zero')
else:
    print('A is negative')

# OR can be used in the same way
user = 'James'
access_level = 3
if user == 'admin' or access_level >= 4:
        print('Access granted!')
else:
    print('Access denied!')