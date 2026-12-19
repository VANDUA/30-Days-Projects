# 1. Create an empty tuple
empty=()

# 2. Tuple with sisters and with brothers
brothers=("Jack", "Jon", "Billy")
sisters=("Kate", "Jessica", "Sarah")

# 3. Join the two and assign it to siblings
siblings=brothers+sisters
print(siblings)

# 4. Number of siblings
print(len(siblings))

# 5. Modify and add the name of parents, assign to a new variable
parents=("Mom", "Dad")
family_members=siblings+parents
print(family_members)

# LEVEL 2
# 1. Unpack from family members
print(family_members)
print(siblings)
print(parents)

# 2. Create fruits, vegetables, and animal products. Join and assign to a new variable
fruits=("apples", "bananas", "cherries", "watermelon")
vegetables=("carrots", "cabbage", "mushroom")
animal_products=("butter", "cheese", "eggs")
food_stuff_tp=(fruits+vegetables+animal_products)
print(food_stuff_tp)

# 3. Change the variable from a tuple to a list
food_stuff_lt=list(food_stuff_tp)
print(food_stuff_lt)

# 4. Slice out the middle item(s) from the tuple
middle_index=len(food_stuff_tp)//2
print(middle_index)
print(food_stuff_tp[0:4]+food_stuff_tp[6:])

# 5. Slice out the first and last three
print(food_stuff_tp[3:-3])

# 6. Delete it completely
del food_stuff_tp

# 7. Check if two different items exist in a tuple
nordic_countries = ('Denmark', 'Finland','Iceland', 'Norway', 'Sweden')
print("Nordic Countries: ",nordic_countries)
print("Estonia is Nordic: ", "Estonia" in nordic_countries)
print("Iceland is Nordic: ", "Iceland" in nordic_countries)