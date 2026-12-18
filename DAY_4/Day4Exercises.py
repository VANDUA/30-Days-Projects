# 1. Concatenate a tuple into a single string
tup1=['thirty', 'days', 'of', 'python']
conc1=' '.join(tup1)
print(conc1)

# 2. Concatenation #2
tup2=['coding', 'for', 'all']
conc2=' '.join(tup2)
print(conc2)

# 3. Declare
company='Coding For All'

# 4. Print
print(company)

# 5. Length of string
print(len(company))

# 6. Change to uppercase
print(company.upper())

#7.Change to lowercase
print(company.lower())

# 8. Capitalize, title, and swapcase the string
print(company.capitalize())
print(company.title())
print(company.swapcase())

# 9. Cut out the first word
last_2=company[7:]
print(last_2)

# 10. Check for the word "Coding"
print(company.find('Coding')) # 0, as the string starts with the word.
# alternatively, better:
exists="Coding" in company
print(exists)

# 11. Replace a word in the string
print(company)
print(company.replace('Coding', 'Python'))

# 12. Change last word now
phrase="Python for Everyone"
print(phrase.replace("Everyone", "All"))

# 13. Split string
print(company.split())

# 14. Split a string at a comma
challenge="Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon"
split=(challenge.split(','))
print(split)

# 15. What character is at index 0 in the string?
print(company[0]) # C

# 16. Last index of the string?
print(company[-1]) # L

# 17. Index 10?
print(company[10]) # space

# 18. Acronym for Python for Everyone
print(phrase)
abbreviation = "".join(word[0].upper() for word in phrase.split())
print(abbreviation)

# 19. Acronym for Coding for All
print(company)
acronym="".join(word[0].upper() for word in company.split())
print(acronym)

# 20. Index the position of C
print(company)
print(company.index('C'))

# 21. Index the occurrence of F
print(company)
print(company.index("F"))

# 22. rFind the position of L 
print(company)
print(company.rfind('l'))

# 23. Find the first occurrence of the word because in a sentence
sentence="You cannot end a sentence with because because because is a conjunction."
print(sentence.index("because"))

# 24. rIndex the last occurrence of because 
print(sentence.rindex("because"))

# 25. Slice out "because because because"
print(sentence.index("sentence"))
print(sentence.rindex("because"))
result=sentence[:31]+sentence[55:]
print(result)

# 26. Find position of first occurrence...again?
sentence="You cannot end a sentence with because because because is a conjunction."
print(sentence.index("because"))

# 27. Slice it out again
print(sentence.index("sentence"))
print(sentence.rindex("because"))
result=sentence[:31]+sentence[55:]
print(result)

# 28. Check if company starts with Coding
print(company.startswith("Coding"))

# 29. Ends with Coding?
print(company.endswith("Coding"))

# 30. Remove trailing spaces
start='   Coding For All      '
step2=start.replace('   ', '\t')
result=step2.expandtabs(0)
print(result) # might be a better way to do this but it's 2:00am

# 31. Which variable returns true?
one="30DaysOfPython"
two="thirty_days_of_python"
print(one.isidentifier())
print(two.isidentifier()) # True

# 32. Join a list
list=['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']
result=", ".join(list)
print(result)

# 33. Use an escape sequence to separate sentences
print("I am enjoying this challenge. \nI just wonder what is next.")

# 34. Tab escape sequence to write lines
print('Name\tAge\tCountry\tCity')
print('Asabeneh\t250\tFinland\tHelsinki')

# 35. Demonstrate string formatting to display equation results
radius=10
area=3.14*radius**2
result="The area of a circle with radius {} is {} meters square." .format(radius, area)
print(result)

# 36. Print several equations
A=8
B=6
print('{}+{}={}' .format(A, B, A+B))
print('{}-{}={}' .format(A,B,A-B))
print('{}*{}={}' .format(A,B,A*B))
print('{}/{}={}' .format(A,B,A/B))
print('{}%{}={}' .format(A,B,A%B))
print('{}//{}={}' .format(A,B,A//B))
print('{}**{}={}' .format(A,B,A**B))