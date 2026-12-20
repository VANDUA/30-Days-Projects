# sets
it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'}
A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}
age = [22, 19, 24, 25, 26, 24, 25, 24]

# 1. Find length of it_companies
print(len(it_companies))

# 2. Add 'Twitter' to it_companies
it_companies.add('Twitter') # I miss when it was called twitter
print(it_companies)

# 3. Insert multiple companies to that set
others={'Anthropic', 'OpenAI'}
it_companies.update(others)
print(it_companies)

# 4. Remove one
it_companies.remove('OpenAI')
print(it_companies)

# 5. Difference between remove and discard
# Discard will not return an error if the intended removal is not found
dis=it_companies.discard('OpenAI')
print(dis)

# LEVEL 2
# 1. Join A and B
print(A.union(B))

# 2. Find A intersection B
print(A.intersection(B))

# 3. Is A a subset of B?
print(A.issubset(B))

# 4. A and B disjoint?
print(A.isdisjoint(B))

# 5. Join A with B and B with A
print(A.union(B), B.union(A))

# 6. Symmetric difference of A and B
print(A.symmetric_difference(B))

# 7. Delete both sets completely
del A
del B

# LEVEL 3
# 1. Convert ages to a set and compare the length of the list and set
ageset=set(age)
print(ageset)
print("Set is less than list: ",len(ageset)<=len(age))

# 2. Explain difference between following data types
list1=[1, 2, 3] # lists can be changed, ordered, duplicated
# lists also allow a mix of data types
tuple1=(4, 5, 6) # fixed once created, but can be ordered, duplicated, or indexed
# tuples allow a mix of data types
set1={7, 8, 9} # can be changed, but not ordered, duplicated, or indexed
# sets allow a mix of immutable data types
string1="1", "2", "3" # Strings are fixed, but can be ordered, duplicated or indexed
# strings only allow text characters
print(list1)
print(tuple1)
print(set1)
print(string1)

# 3. How many unique words are used in a sentence?
sentence="I am a teacher and I love to inspire and teach people."
setwords=set(sentence.split())
print(len(setwords))