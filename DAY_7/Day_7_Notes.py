# Day 7: Sets
empty_set=set()
fruits={'banana', 'orange', 'mango', 'lemon'}
print(fruits)

# most other commands are the same as tuples and lists
# Once a set is created items cannot be changed, but can be added
print(fruits)
fruits.add('lime') # adds only one item
print(fruits)
vegetables={'tomato', 'potato', 'cabbage', 'onion'}
fruits.update(vegetables) # adds multiple items
print(fruits)

# Remove an item from a set using .remove()
# Check it is there first, or remove will show an error
print("potato" in fruits)
fruits.remove('potato')
print(fruits)
# .pop() also works here
removed_item=fruits.pop() # will remove a random item from the list
print(removed_item)

# .clear() works to clear items from the set, while
# del removes the entire set
list1=["item1", "item2", "item3"]
set1=set(list1)
print(set1)

# Sets can be joined by using either .update()
# OR by using .union() which returns a new set

# .intersection() returns a set of items in both sets

# A set can be a subset or super set
whole_numbers = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
even_numbers = {0, 2, 4, 6, 8, 10}
whole_numbers.issubset(even_numbers) # False, because it is a super set
whole_numbers.issuperset(even_numbers) # True
python = {'p', 'y', 't', 'h', 'o','n'}
dragon = {'d', 'r', 'a', 'g', 'o','n'}
python.issubset(dragon)     # False

# Check the difference between two with .difference()
whole_numbers = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
even_numbers = {0, 2, 4, 6, 8, 10}
whole_numbers.difference(even_numbers) # {1, 3, 5, 7, 9}
python = {'p', 'y', 't', 'o','n'}
dragon = {'d', 'r', 'a', 'g', 'o','n'}
python.difference(dragon)     # {'p', 'y', 't'}  - the result is unordered (characteristic of sets)
# python - dragon
dragon.difference(python)     # {'d', 'r', 'a', 'g'}
# dragon - python

# Finding SYMMETRIC DIFFERENCE means
# to return a set that contains all items from both
whole_numbers = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
some_numbers = {1, 2, 3, 4, 5}
whole_numbers.symmetric_difference(some_numbers) # {0, 6, 7, 8, 9, 10}
python = {'p', 'y', 't', 'h', 'o','n'}
dragon = {'d', 'r', 'a', 'g', 'o','n'}
python.symmetric_difference(dragon)  # {'r', 't', 'p', 'y', 'g', 'a', 'd', 'h'}
# python ^ dragon

# Two sets who do not have a common item are called disjoint sets
# Use .isdisjoint() to check if they are
even_numbers = {0, 2, 4 ,6, 8}
odd_numbers = {1, 3, 5, 7, 9}
even_numbers.isdisjoint(odd_numbers) # True, because no common item
python = {'p', 'y', 't', 'h', 'o','n'}
dragon = {'d', 'r', 'a', 'g', 'o','n'}
python.isdisjoint(dragon)  # False, there are common items {'o', 'n'}