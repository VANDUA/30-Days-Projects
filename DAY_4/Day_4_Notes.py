# Strings
letter='p'  # A string can be a single character, or a bunch of text
print(letter)
print(len(letter))
greeting="Hello World"  # Can use single or double quotes
print(greeting)
print(len(greeting))
sentence= "I am enjoying 30 Days of Python" # Can have a space after =
print(sentence)

# Multiline Strings require triple (''' or """) quotes
multiline_string= '''This is filler text. I am a student.
This is my first attempt at coding.'''
print(multiline_string)

# To connect strings, use +
first_name='Josh'
last_name='V'
space=' '
full_name=first_name+space+last_name
print(full_name)
print(len(first_name))
print(len(last_name))
print(len(first_name)>len(last_name))
print(len(full_name))

# Escape Sequences in Strings
print('I hope everyone is having a good day. \nAre you?') # Line Break
print('Days\tTopics\tExercises') # Adds a tab, or 4 spaces
print('Day 1\t5\t5')
print('Day 2\t6\t20')
print('Day 3\t5\t23')
print('Day 4\t1\t35')
print('This is a backslash symbol (\\)') # To write a backslash within a string
print('In every programming language, it starts with \"Hello, World!\"') # Writes double quotes inside single

# Old Style String Formatting
first_name='Josh'
last_name='V'
language='Python'
formatted_string='My name is %s %s. I am learning %s' %(first_name, last_name, language)
print(formatted_string) # This variation formats strings only
radius=10
pi=3.14
area=pi*radius**2
formatted_string2='The area of the circle with a radius %d is %.2f.' %(radius, area,) # 2 is the amount of digits after the point
print(formatted_string2) # This variation formats strings and numbers
python_libraries=['Django', 'Flask', 'NumPy', 'Matplotlib', 'Pandas']
formatted_string3="The following are Python libraries: %s" %(python_libraries)
print(formatted_string3) # This variation formats tuples

# New Style String Formatting
first_name='Josh'
last_name='V'
language='Python'
formatted_string1='My name is {} {}. I am learning {}.' .format(first_name, last_name, language)
print(formatted_string1) # formats standard string values
A=4
B=3
print('{} + {} = {}' .format(A, B, A+B))
print('{} - {} = {}' .format(A, B, A-B))
print('{} * {} = {}' .format(A, B, A*B))
print('{} / {} = {:.2f}' .format(A, B, A/B)) # limits to 2 decimal places
print('{} % {} = {}' .format(A, B, A%B))
print('{} // {} = {}' .format(A, B, A//B))
print('{} ** {} = {}' .format(A, B, A**B))
radius=10
pi=3.14
area=pi*radius**2
formatted_string="Area of a circle with a radius of {} is {:.2f}." .format(radius, area)
print(formatted_string)

# String Interpolation/F-Strings
A=4
B=3
print(f'{A}+{B}={A+B}')
print(f'{A}-{B}={A-B}')
print(f'{A}*{B}={A*B}')
print(f'{A}/{B}={A/B:.2f}') # add :.2f to format decimals
print(f'{A}%{B}={A%B}')
print(f'{A}//{B}={A//B}')
print(f'{A}**{B}={A**B}')
# So why was it so complicated before? Rabbit hole.

# Strings as Sequences of Characters
language='PYTHON'
a,b,c,d,e,f=language # unpacking sequence chars into variables
print(a)
print(b)
print(c)
print(d)
print(e)
print(f)

# Assessing Characters in Strings by INDEX
language='PYTHON'
first_letter=language[0]
print(first_letter)
second_letter=language[1]
print(second_letter)
last_index=len(language)-1 # assessing last letter WITHOUT COUNTING
last_letter=language[last_index] # assigning it to a variable
print(last_letter)
# Negative indexing
language='PYTHON'
last_letter=language[-1]
print(last_letter)
second_last=language[-2]
print(second_last)

# Slicing Strings into SUBSTRINGS
first_three=language[0:3] # Starts at 0 index. up to 3, does not include 3.
print(first_three)
last_three=language[3:6]
print(last_three)

greeting='Hello World!'
print(greeting[::-1]) # REVERSES A STRING

language='PYTHON'
pto=language[0:6:2] # Skips letters
print(pto)

# Formatting Strings
challenge = 'thirty days of python'
print(challenge.capitalize()) # CAPITALIZE
challenge = 'thirty days of python'
print(challenge.count('y')) # COUNT OCCURRENCES
print(challenge.count('y', 7, 14))
print(challenge.count('th')) 
challenge = 'thirty days of python'
print(challenge.endswith('on'))   # Ends With. Self explanatory
print(challenge.endswith('tion'))
challenge = 'thirty\tdays\tof\tpython'
print(challenge.expandtabs()) # Replaces tab character with spaces
print(challenge.expandtabs(10)) # Customize tab space
challenge = 'thirty days of python'
print(challenge.find('th'))  # Returns INDEX of first occurrence
print(challenge.find('b')) # If not found, returns -1
challenge = 'thirty days of python'
print(challenge.rfind('y'))  # Finds LAST occurrence
print(challenge.rfind('b')) 
first_name = 'Josh'
last_name = 'V'
age = 26
job = 'student'
country = 'USA'
sentence = 'I am {} {}. I am a {}. I am {} years old. I live in {}.'.format(first_name, last_name, job, age, country)
print(sentence) # Formats values into a designated string
radius = 10
pi = 3.14
area = pi * radius ** 2
result = 'The area of a circle with radius {} is {}'.format(str(radius), str(area))
print(result) # Allows for input of numbers into an equation
challenge = 'thirty days of python'
sub_string = 'da'
print(challenge.index(sub_string))  # Returns lowest INDEX of any value, raises an error if not found
print(challenge.index(sub_string, 6)) # adding a number starts the search at a different index, default 0.
challenge = 'thirty days of python'
sub_string = 'da'
print(challenge.rindex(sub_string))  # Same as above but last INDEX now
print(challenge.rindex(sub_string, 6))
print(challenge.rindex('on', 8)) # If the value is not found using index() it will stop and return an ERROR
challenge = 'ThirtyDaysPython'
print(challenge.isalnum()) # Checks if alphanumeric characters
challenge = '30DaysPython'
print(challenge.isalnum()) # True
challenge = 'thirty days of python'
print(challenge.isalnum()) # False, space is not an alphanumeric character
challenge = 'ThirtyDaysPython'
print(challenge.isalpha()) # True, checks if all are alphabet characters. (A-Z, a-z)
challenge = 'thirty days of python'
print(challenge.isalpha()) # False, space is once again excluded
challenge = '\u00B2'
print(challenge.isdigit())   # True, checks if all in the string are decimal (0-9)
challenge = '12 3'
print(challenge.isdecimal())  # False, space not allowed
challenge = '\u00B2'
print(challenge.isdigit())   # True 
challenge = '12 3'
print(challenge.isdecimal())  # False, space not allowed
num='10'
print(num.isnumeric()) # True, same as above just more extra characters)
num='10.5'
print(num.isnumeric()) # False
challenge = '30DaysOfPython'
print(challenge.isidentifier()) # False, because it starts with a number
challenge = 'thirty_days_of_python'
print(challenge.isidentifier()) # True
challenge = 'thirty days of python'
print(challenge.islower()) # True
challenge = 'Thirty days of python'
print(challenge.islower()) # False
challenge = 'thirty days of python'
print(challenge.isupper()) #  False
challenge = 'THIRTY DAYS OF PYTHON'
print(challenge.isupper()) # True
web_tech = ['HTML', 'CSS', 'JavaScript', 'React']
result = ' '.join(web_tech)
print(result) # 'HTML CSS JavaScript React'
challenge = 'thirty days of pythoonnn'
print(challenge.strip('noth')) # 'irty days of py'
challenge = 'thirty days of python'
print(challenge.replace('python', 'coding')) # 'thirty days of coding'
challenge = 'thirty days of python'
print(challenge.split()) # ['thirty', 'days', 'of', 'python']
challenge = 'thirty, days, of, python'
print(challenge.split(', ')) # ['thirty', 'days', 'of', 'python']
challenge = 'thirty days of python'
print(challenge.title()) # Thirty Days Of Python
challenge = 'thirty days of python'
print(challenge.swapcase())   # THIRTY DAYS OF PYTHON
challenge = 'Thirty Days Of Python'
print(challenge.swapcase())  # tHIRTY dAYS oF pYTHON
challenge = 'thirty days of python'
print(challenge.startswith('thirty')) # True
challenge = '30 days of python'
print(challenge.startswith('thirty')) # False