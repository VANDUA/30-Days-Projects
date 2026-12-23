# 1. Create an empty dictionary called dog
dog = {}
print(dog)

# 2. Add keys and values 
dog = {
    "name": "Salem",
    "breed": "black lab",
    "legs": "...4?",
    "age": "6"
}
print(dog)

# 3. Create a student dictionary, add keys
student = {
    "first_name": "Josh",
    "last_name": "V",
    "gender": "male",
    "age": 26,
    "marital_status": True,
    "Skills": ["Python", "JavaScript"],
    "Adress":{
        "Country": "USA",
        "City": "DC"
    }
}
print(student)

# 4. Get the length
print(len(student))

# 5. Get value of skills and check data type
skillsvalue=student["Skills"]
print(skillsvalue)
print(type(skillsvalue))

# 6. Modify the skills values by adding one or two
student.update({"Skills": ["Python", "JavaScript", "HTML"]})
print(student)

# 7. Dictionary Keys as list
keys=student.keys()
print(keys)

# 8. Dictionary Values as list
values=student.values()
print(values)

# 9. Change dictionary to tuples
items=student.items()
print(items)

# 10. Delete one of the items in the dictionary
student.popitem()
print(student)

# 11. Delete a dictionary
del dog