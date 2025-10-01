
# age as integer variable

age = 27

# height as float variable

height = 5.5

# variable storing a complex number

complex_number = 2 + 3j

# prompts to user to enter base and height of triangle and calculate its area
base = float(input("Enter base : "))
height = float(input("Enter height: ")) 
area = 0.5 * base * height
print("The area of the triangle:", area) 

# prompts to user to enter side a, side b and side c of triangle and calculate its perimeter
side_a = float(input("Enter side a: "))
side_b = float(input("Enter side b: "))
side_c = float(input("Enter side c: "))
perimeter = side_a + side_b + side_c
print("The perimeter of the triangle:", perimeter)

# radius and calulate area of circle and circumference of circle
radius = int(input("Enter radius of circle: "))
area_of_circle = 3.14 * radius * radius
circumference = 2 * 3.14 * radius
print("The area of the circle:", area_of_circle)
print("The circumference of the circle:", circumference)

#calculate slope, x-intercept and y-intercept of y = 2x -2
# y = mx + c
# m = (y-c)/x

m = 2
c = -2
x_intercept = -c/m
y_intercept = c
slope = m
print("slope: ", slope)
print("x-intercept: ", x_intercept)
print("y-intercept: ", y_intercept)

# slope is m=(y2-y1)/(x2-x1), find the slope and euclidean distance between point (2, 2) and point (6,10)

m = (10 - 2) / (6 - 2)
print("slope: ", m)
Eucleadian_distance = ((6 - 2)**2 + (10 - 2)**2)**0.5
print("Eucleadian distance : ", Eucleadian_distance)

# compare slopes in last 2 tasks

slope1 = 2
slope2 = 2
print(slope1 == slope2)

# value of y(y=x^2+6x+9). try to use different x values and figure out at what x value y is 0.

x = int(input("Enter value of x: "))
y = x**2 + 6*x + 9
print("The value of y is: ", y)

# find the length of 'python' and 'dragon' and make a falsy comparison statement.

len_python = len('python')
len_dragon = len('dragon')
print(len_python > len_dragon)

# use and operator to check if 'on' is found in both 'python' and 'dragon'

print('on' in 'python' and 'on' in 'dragon')

# use in operator to check if 'jargon' is in the sentence 'I hope this course is not full of jargon'

print('jargon' in 'I hope this course is not full of jargon')

# there is no 'on' in both dragon and python

print('on' not in 'python' and 'on' not in 'dragon')

# find the length of the text 'python' and convert the value to float and convert it to string

length_python = len('python')
length_float = float(length_python)
length_string = str(length_float)
print("length is ",length_string)

# check even number or not using python

number = int(input("Enter a number: "))
print(number % 2 == 0)     
print("The number is even" if number % 2 == 0 else "since the remainder is not zero, the number is odd") ### if output is true it says, true and then number is even

# check if the floor division of 7 by 3 is equal to the int converted value of 2.7

print(7 // 3 == int(2.7))

# check if type of '10' is equal to type of 10

print(type('10') == type(10))

# check if int('9.8') is equal to 10

print(int(float('9.8')) == 10)        

# prompts the user to enter hours and rate per hour. calculate pay of the person

hours = float(input("Enter hours: "))
rate_per_hour = float(input("Enter rate per hour: "))
pay = hours * rate_per_hour
print("Your weekly earning is: ", pay)

# Prompts the user to enter number of years. calculate the number of seconds a person can live. assume a person lives hundred years

years = int(input("Enter number of years you have lived: "))  ##assume statement is not considered
seconds = years * 365 * 24 * 60 * 60
print("You have lived for ", seconds, " seconds.")







