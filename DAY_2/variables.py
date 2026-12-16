# Day 2: 30 Days of Python Programming

first_name='Josh'
last_name='V'
full_name='Joshua V'
country='USA'
city='DC'
age='26'
year='2026'
is_married=True
is_true=False
is_light_on='No'
first_name, last_name, country, city, age, is_married = 'Josh', 'V', 'USA', 'DC', 26, True

# LEVEL 2 EXERCISES
print(type(first_name))
print(type(last_name))
print(type(age))
print(type(is_married))
print(type(is_light_on))

print(len(first_name))
print(len(last_name))
print(len(first_name)<=len(last_name))

num_one=5
num_two=4
total=num_one+num_two
print(total)
diff=num_one-num_two
print(diff)
product=num_one*num_two
print(product)
division=num_one/num_two
print(division)
remainder=num_one%num_two
print(remainder)
exp=num_one**num_two
print(exp)
floor_division=num_one//num_two
print(floor_division)

radius=30
area_of_circle=(3.14*radius)**2
print(area_of_circle)
diameter=2*radius
print(diameter)
circumference=3.14*diameter
print(circumference)

first_name=input("What is your first name?")
last_name=input("What is your last name?")
country=input("What country are you from?")
age=input("How old are you?")
print(first_name, last_name, country, age)