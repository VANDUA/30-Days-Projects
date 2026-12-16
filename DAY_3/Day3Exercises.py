age=26 # 1. Declare age as integer
print(type(age))

height_inches=73.5 # 2. Declare height as float
height_cm=height_inches*2.54
print(height_cm)
print(type(height_cm))

complex_num=2+7j # 3. Declare a complex number variable

# 4. Write a script for user-input triangle area
triangle_base=float(input('Triangle Base: '))
triangle_height=float(input('Triangle Height: '))
triangle_area=(0.5*triangle_base*triangle_height)
print('Area: ',triangle_area) # Triangle area = (0.5*base*height)

# 5. Write a script for user-input triangle perimeter
side_a=float(input('Side A: '))
side_b=float(input('Side B: '))
side_c=float(input('Side C: '))
Perimeter=side_a+side_b+side_c
print('Perimeter: ', Perimeter)

# 6. Write a script for user-input rectangle area
rectangle_length=float(input('Rectangle Length: '))
rectangle_height=float(input('Rectangle Height: '))
rectangle_area=(2*(rectangle_height*rectangle_length))
print('Area: ',rectangle_area)

# 7. Write a script for user-input circle area & circumference
circle_radius=float(input('Radius: '))
circle_diameter=float(2*circle_radius)
circle_circumference=float(3.14*circle_diameter)
circle_area=float(3.14*circle_radius**2)
print('Circumference: ',circle_circumference)
print('Area: ',circle_area)

# 8. Calculate slope, x-intercept, and y-intercept of y=2x-2
formula=input("Enter formula, with a space between numbers: ")
numbers=formula.split()
Line_Slope=float(numbers[2])
Y_Intercept=float(numbers[5])
if Line_Slope==0:
    if Y_Intercept==0:
        print('Infinite, lies on X-Axis')
    else:
        print('Horizontal with no X-Intercept')
else:
    X_Intercept=float(-Y_Intercept/Line_Slope)
    print('Slope: ',Line_Slope)     # 2.0
    print('Y-Intercept: ','0,', Y_Intercept)   # (0, -2.0)
    print('X-Intercept: ',X_Intercept,', 0')   # (1.0, 0)

# 9. Find Slope and Euclidean Distance between (2,2) and (6,10)
Point_X1=float(input('X1: '))
Point_Y1=float(input('Y1: '))
Point_X2=float(input('X2: '))
Point_Y2=float(input('Y2: '))
Line_Slope=float((Point_Y2-Point_Y1)/(Point_X2-Point_X1))
Euclidean_Distance=float((Point_X2-Point_X1)**2+(Point_Y2-Point_Y1)**2)**0.5
print('Slope: ',Line_Slope)     # 2.0
print('Distance: ',Euclidean_Distance) # 8.944

# 10. Compare Slopes from 8 and 9
Slope_8=2.0
Slope_9=2.0
print(Slope_8==Slope_9) # True

# 11. Calculate y for (y=x^2+6x+9), find y=0
x_value=float(input('Input an X value: '))
y_value=(x_value**2)+(6*x_value)+9
print('y= ',y_value) 
# Quadratic version
QFA=float(input('Enter coefficient A: '))
QFB=float(input('Enter coefficient B: '))
QFC=float(input('Enter coefficient C: '))
if QFA==0:
    print('Error: "A" cannot be 0.')
else:
    discriminant=(QFB**2)-(4*QFA*QFC)
    if discriminant>0:
        Positive_X=(-QFB+(discriminant**0.5))/(2*QFA)
        Negative_X=(-QFB-(discriminant**0.5))/(2*QFA)
        print('Two real solutions: X1= ',Positive_X, 'X2= ',Negative_X)
    elif discriminant==0:
        Real_X=-QFB/(2*QFA)
        print('One real solution: X= ',Real_X)
    else:
        print('No real solutions/Negative Discriminant')
# y=0 at -3.0

# 12. Compare length and make a false comparison
print(len('PYTHON'))
print(len('DRAGON'))
print(len('python') != len('dragon'))

# 13. Use AND to check if 'on' is found in the above words
check1='on' in 'python' and 'on' in 'dragon'
print(check1)

# 14. Word check in a sentence
sentence='I hope this course is not full of jargon.'
sentence_check='jargon' in sentence
print(sentence_check)

# 15. Change to NOT IN
check1='on' not in 'python' and 'on' not in 'dragon'
print(check1)

# 16. Convert text to float, then to str
variable1=len('PYTHON')
variable2=float(variable1)
variable3=str(variable2)
print(variable1)
print(variable2)
print(variable3)

# 17. Check even numbers with Python
Number_Check=float(input('Number: '))
Even_Or_Not=float(Number_Check%2)
if Even_Or_Not==0:
    print('Even Number')
else:
    print('Odd Number')

# 18. Compare floor div of 7//3 and the int value of 2.7
floor_div=7//3
integer=int(2.7)
print(floor_div==integer) # True, 2

# 19. Check types of '10' and 10
print(type('10'))
print(type(10))
print(type('10')==type(10)) # False, Str vs Int

# 20. Check equality of int('9.8') and 10
transfer1=float('9.8')
transfer2=int(transfer1)
print(transfer2)
print(10)
print(transfer2==10) # False, 9 and 10 are not equal. Int rounds down

# 21. Calculate Pay based off of Hours and Rate
Hours=float(input('Enter Hours: '))
Rate=float(input('Enter Hourly Rate: '))
Pay=float(Hours*Rate)
print('$',Pay, 'Before Tax')

# 22. Convert time lived to time before death.
Years=float(input('Enter your age: '))
Months=float(Years*12)
Weeks=float(Months*4)
Days=float(Weeks*7)
Hours=float(Days*24)
Minutes=float(Hours*60)
Seconds=float(Minutes*60)
Lifespan=float(100.0*3153600000)
Seconds_Left=float(((Lifespan-Seconds)/60)/60)
print('Years Old: ',Years)
print('Time Remaining: ', Seconds_Left)

# 23. Display table in Python
table_data = [
    [1, 1, 1, 1, 1],
    [2, 1, 2, 4, 8],
    [3, 1, 3, 9, 27],
    [4, 1, 4, 16, 64],
    [5, 1, 5, 25, 125],
]
for row in table_data:
    print(f"{row[0]:<4} {row[1]:<4} {row[2]:<4} {row[3]:<4} {row[4]:<4}")