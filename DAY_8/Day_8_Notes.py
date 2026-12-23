# Day 8: Dictionaries

person = {
    'first_name':'Josh',
    'last_name':'V',
    'age':26,
    'country':'USA',
    'is_marred':True,
    'skills':['Python', 'JavaScript'],
    'address':{
        'street':'Space street',
        'zipcode':'02210'
    }
    }

print(len(person))

# To access dictionary items, use its key name
print(person['first_name'])
# This will raise an error if the key does not exist
# Use .get() to check if it does
print(person.get('first_nam'))

# Add variable to a dictionary using:
person['job_title']='teacher'
# OR add to an existing value with:
print(person['skills'].append('HTML'))

# Modifying items in a dictionary is just updating the key
person['first_name']='Jack'
print(person)

# Checking Keys
print('first_name' in person)

# Use .pop(key) to remove an item with the specified key name
person.pop('first_name')
print(person)
# .popitem() removes the last item
person.popitem()
print(person)
# del removes an item with the specified key name
del person['address']
print(person)

print(person.items()) # changes the dictionary to a list of tuples

person_copy=person.copy # copies the original to a new dictionary

# print(person.clear) Removes all items from the dictionary

del person_copy # Removes the entire thing

keys=person.keys()
print(keys) # gives all keys of a dictionary as a list

values=person.values()
print(values) # gives all values of the dictionary as a list