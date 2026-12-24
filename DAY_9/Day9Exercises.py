# 1. Get user input for age, arrange for feedback
user_age=float(input("Enter your age: "))
underage=int(18-user_age)
if user_age>=18:
    print("You are old enough to drive.")
else:
    print("You must wait", underage, "years to drive.")

# 2. Compare values of my_age and your_age
my_age=26
your_age=float(input("Enter your age: "))
older=float(my_age-your_age)
younger=float(your_age-my_age)
if my_age>your_age:
    print("I am", older, "years older than you")
elif my_age==your_age:
    print("We are the same age")
else:
    print("You are", younger, "years older than me")

# 3. Get two numbers from the user and present greater
number_1=float(input("Number 1: "))
number_2=float(input("Number 2: "))
if number_1>number_2:
    print(number_1, "is greater than", number_2)
elif number_1==number_2:
    print(number_1, "is equal to", number_2)
else:
    print(number_1, "is less than", number_2)

# LEVEL 2
# 1. Grade students according to score
score=float(input("What was the student's grade? "))
if score < 60:
    print(score," F")
elif 60 <= score < 70:
    print(score," D")
elif 10 <= score < 80:
    print(score," C")
elif 50 <= score <= 90:
    print(score, " B")
else:
    print(score," A")

# 2. Get the month, check what season it is
month=input("What month is it? ")
seasons={
    "December": "Winter",
    "January": "Winter",
    "February": "Winter",
    "March": "Spring",
    "April": "Spring",
    "May": "Spring",
    "June": "Summer",
    "July": "Summer",
    "August": "Summer",
    "September": "Autumn",
    "October": "Autumn",
    "November": "Autumn"
}
if month in seasons:
    print(f"It is {month}, the season is {seasons[month]}.")

# 3. List fruits. Add user input. If the user inputs a new fruit, add to the list.
fruits=["banana", "orange", "mango", "lemon"]
user_fruit=input("Name a fruit: ")
if user_fruit in fruits:
    print("This fruit is already listed.")
else:
    fruits.append(user_fruit)
    print(fruits)

# LEVEL 3
# 1. Person dictionary
person={
    "first_name": "Josh",
    "last_name": "V",
    "age": 26,
    "country": "USA",
    "is_married": True,
    "skills": ["Python", "JavaScript", "HTML"],
    "address": {
        "street": "space street",
        "zipcode": "12345"
    }
}
# 1a. Check if skills exists, and print the middle
keys=person.keys()
skills = person.get("skills")
if skills:
    print("Skills exists:", skills[1])
# 1b. Check if skills exists, check for Python and print
if skills:
    print("Skills exists, Python:")
    if "Python" in skills:
        print("Python" in skills)
    else: print("idk man")

# 1c. Differentiate between a front end, back end, and full stack developer
    if "React" in skills and "Node" in skills and "MongoDB" in skills:
        print("They are a fullstack developer")
    elif "Node" in skills and "Python" in skills and "MongoDB" in skills:
        print("They are a backend developer")
    elif "JavaScript" in skills and "React" in skills:
        print("They are a frontend developer")
    else:
        print("Student")
# 1d. If married and live in USA print info
married=person.get("is_married")
country=person.get("country")
firstname=str(person.get("first_name"))
lastname=str(person.get("last_name"))
fullname=(firstname)+" "+ (lastname)
if married==True:
    if country=="USA":
        print(fullname, "lives in", country,". He is married")