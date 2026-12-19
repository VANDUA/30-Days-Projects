# Day 5: Lists

lst=list()
empty_list=list() # empty list, no item
print(len(empty_list))
# alternatively
empty_list=[]
print(len(empty_list))

# Lists with initial values
fruits=["banana", "orange", "mango", "lemon"]
vegetables=["Tomato", "Potato", "Cabbage", "Onion", "Carrot"]
animal_products=["milk", "meat", "butter", "yogurt"]
web_techs=["HTML", "CSS", "JS", "React", "Redux", "Node", "MongDB"]
countries=["Finland", "Estonia", "Denmark", "Sweden", "Norway"]
print("Fruits:", fruits)
print("Number of fruits:", len(fruits))
print("Vegetables:", vegetables)
print("Number of vegetables:", len(vegetables))
print("Animal Products:", animal_products)
print("Number of animal products:", len(animal_products))
print("Web Technology:", web_techs)
print("Number of web technologies:", len(web_techs))
print("Countries:", countries)
print("Number of countries:", len(countries))
lst=['Josh', 26, True, {'country:':'USA', 'city':'DC', }] # Lists can contain multiple data types

# Accessing List Items Using Positive Indexing
first_fruit=fruits[0] # accesses the first item with its index
print(first_fruit)
second_fruit=fruits[1]
print(second_fruit)
last_index=len(fruits)-1
last_fruit=fruits[last_index]
print(last_fruit)
# Negative Indexing works as well
first_fruit=fruits[-4]
print(first_fruit)

# Unpacking
first_fruit, second_fruit, third_fruit, *rest=fruits
print(first_fruit)
print(second_fruit)
print(third_fruit)

# Slicing Items from a List
fruit=["banana", "orange", "mango", "lemon"]
all_fruits1=fruit[0:4] # Will return all the fruits
all_fruits2=fruit[0:] # If there is no stop it takes the rest
orange_and_mango=fruit[1:3] # This one does not include index 0
orange_mango_lemon=fruit[1:]
orange_and_lemon=fruits[1::2] # STEP. This will take every nth item, in this case second item, starting from the second
print(orange_and_mango)
print(orange_and_lemon)
# The same results can be achieved through Negative Indexing
all_fruits=fruits[-4:]
print(all_fruits)
reverse_fruits=fruits[::-1] # Lists in reverse order
print(reverse_fruits)

# Modifying a List
fruits[0]='avocado'
print(fruits)
fruits[1]='apple'
print(fruits)
last_index=len(fruits)-1
fruits[last_index]='lime'
print(fruits)

# Checking items in a list
fruits = ['banana', 'orange', 'mango', 'lemon']
does_exist = 'banana' in fruits
print(does_exist)  # True
does_exist = 'lime' in fruits
print(does_exist)  # False

# To add items to the end of a list, use .append()
fruits.append('apple')
print(fruits)

# .insert() allows a specified place addition
fruits = ['banana', 'orange', 'mango', 'lemon']
fruits.insert(2, 'apple')
print(fruits)

# Remove items with .remove()
fruits = ['banana', 'orange', 'mango', 'lemon']
fruits.remove('banana')
print(fruits)

# .pop() also removes the specified index, or last if unspecified
fruits = ['banana', 'orange', 'mango', 'lemon']
fruits.pop()
print(fruits)

# del also deletes within index range OR delete the list entirely
fruits = ['banana', 'orange', 'mango', 'lemon', 'kiwi', 'lime']
del fruits[1:3]     # this deletes items between given indexes, so it does not delete the item with index 3!
print(fruits)       # ['orange', 'lime']
del fruits
# print(fruits)       # This would give: NameError: name 'fruits' is not defined

# .clear() empties the list
fruits=["banana", "orange", "mango", "lemon"]
fruits.clear()
print(fruits)

# A list can be reassigned by copying
fruits=["banana", "orange", "mango", "lemon"]
fruits_copy=fruits.copy()
print(fruits_copy)

# Lists can also be concatenated, two or more
positive_numbers = [1, 2, 3, 4, 5]
zero = [0]
negative_numbers = [-5,-4,-3,-2,-1]
integers = negative_numbers + zero + positive_numbers
print(integers) # [-5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5]
fruits = ['banana', 'orange', 'mango', 'lemon']
vegetables = ['Tomato', 'Potato', 'Cabbage', 'Onion', 'Carrot']
fruits_and_vegetables = fruits + vegetables
print(fruits_and_vegetables ) # ['banana', 'orange', 'mango', 'lemon', 'Tomato', 'Potato', 'Cabbage', 'Onion', 'Carrot']

# .extend() concatenates through appending
num1 = [0, 1, 2, 3]
num2= [4, 5, 6]
num1.extend(num2)
print('Numbers:', num1) # Numbers: [0, 1, 2, 3, 4, 5, 6]
negative_numbers = [-5,-4,-3,-2,-1]
positive_numbers = [1, 2, 3,4,5]
zero = [0]
negative_numbers.extend(zero)
negative_numbers.extend(positive_numbers)
print('Integers:', negative_numbers) # Integers: [-5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5]
fruits = ['banana', 'orange', 'mango', 'lemon']
vegetables = ['Tomato', 'Potato', 'Cabbage', 'Onion', 'Carrot']
fruits.extend(vegetables)
print('Fruits and vegetables:', fruits ) # Fruits and vegetables: ['banana', 'orange', 'mango', 'lemon', 'Tomato', 'Potato', 'Cabbage', 'Onion', 'Carrot']

# .count() returns the number of times an item appears in a list
fruits = ['banana', 'orange', 'mango', 'lemon']
print(fruits.count('orange'))   # 1
ages = [22, 19, 24, 25, 26, 24, 25, 24]
print(ages.count(24))           # 3

# .index() returns the index of an item in the list
fruits = ['banana', 'orange', 'mango', 'lemon']
print(fruits.index('orange'))   # 1
ages = [22, 19, 24, 25, 26, 24, 25, 24]
print(ages.index(24))           # 2, the first occurrence

# .reverse() reverses the order
fruits = ['banana', 'orange', 'mango', 'lemon']
fruits.reverse()
print(fruits) # ['lemon', 'mango', 'orange', 'banana']
ages = [22, 19, 24, 25, 26, 24, 25, 24]
ages.reverse()
print(ages) # [24, 25, 24, 26, 25, 24, 19, 22]

# .sort() or .sorted() can be used to reorder in different ways
fruits = ['banana', 'orange', 'mango', 'lemon']
fruits.sort()
print(fruits)
fruits.sort(reverse=True)
print(fruits)
ages = [22, 19, 24, 25, 26, 24, 25, 24]
ages.sort()
print(ages)
ages.sort(reverse=True)
print(ages) # .sort() modifies the list
fruits = ['banana', 'orange', 'mango', 'lemon']
print(sorted(fruits))
# Reverse order
fruits = ['banana', 'orange', 'mango', 'lemon']
fruits = sorted(fruits,reverse=True)
print(fruits)     # .sorted() does not modify the original