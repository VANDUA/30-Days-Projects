# Day 10: Loops
# Handling repetitive tasks with while and for
count=0
while count < 5:
    print(count)
    count=count+1

# ELSE can also be added in to create a next step
while count < 5:
    print(count)
    count=count+1
else:
    print(count)

# Break and Continue - Part 1
# Break gets out of or stops the loop
while count < 5:
    print(count)
    count=count+1
    if count==3:
        break
# Add continue to skip an iteration and continue with the next
count=0
while count < 5:
    if count == 3:
        count += 1
        continue
    print(count)
    count = count+1

# FOR is used to make a for loop
numbers=[0, 1, 2, 3, 4, 5]
for number in numbers:
    print(number)
language="Python"
# Using FOR on string
for letter in language:
    print(letter)
for i in range(len(language)):
    print(language)
# Using FOR on tuple
numbers = (0, 1, 2, 3, 4, 5)
for number in numbers:
    print(number)

# Looping through a dictionary gives the key
person = {
    'first_name': 'Josh',
    'last_name': 'V',
    'age': 26,
    'country': 'USA',
    'is_married': True,
    'skills': ["Python", "JavaScript", "HTML"],
    'address':{
        'street': 'space street',
        'zipcode': '12345'
    }
}
for key in person:
    print(key)
for key, value in person.items():
    print(key, value)

# Using FOR in a set
it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'}
for company in it_companies:
    print(company)

# Break and Continue - Part 2
numbers = (0, 1, 2, 3, 4, 5)
for number in numbers:
    print(number)
    if number == 3:
        break
# OR 
numbers=(0,1,2,3,4,5)
for number in numbers:
    print(number)
    if number == 3:
        continue
    print('Next number should be ', number+1) if number !=5 else print("loop's end")
print('outside the loop')

# RANGE is used to return a list of numbers
lst = list(range(11))
print(lst) # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
st = set(range(1, 11))    # 2 arguments indicate start and end of the sequence, step set to default 1
print(st) # {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
lst = list(range(0,11,2))
print(lst) # [0, 2, 4, 6, 8, 10]
st = set(range(0,11,2))
print(st) #  {0, 2, 4, 6, 8, 10}
# for backward from start to end 
lst = list(range(11,0,-2))
print(lst) # [11,9,7,5,3,1]

# Nested FOR loop
person = {
    'first_name': 'Josh',
    'last_name': 'V',
    'age': 26,
    'country': 'USA',
    'is_marred': True,
    'skills': ['JavaScript', 'Python', 'HTML'],
    'address': {
        'street': 'Space street',
        'zipcode': '12345'
    }
}
for key in person:
    if key == 'skills':
        for skill in person['skills']:
            print(skill)

# FOR ELSE
for number in range(11):
    print(number)   # prints 0 to 10, not including 11
else:
    print('The loop stops at', number)

# When statement is required, pass can be used to avoid errora
for number in range(6):
    pass