#Day 3 Exercises
import math

# 1. Declare your age as integer variable
age = 29

# 2. Declare your height as a float variable
height = 1.72

# 3. Declare a variable that store a complex number
complex_num = 4 - 4j

print(complex_num)
print(type(complex_num))


#4. Write a script that prompts the user to enter base and height of the triangle and calculate an area of this triangle (area = 0.5 x b x h).
base = float(input("Enter base of triangle: "))
triangle_height = float(input("Enter height of triangle: "))

area_of_triangle = 0.5 * base * triangle_height
print("Area of triangle:", area_of_triangle)

#5. Write a script that prompts the user to enter side a, side b, and side c of the triangle. Calculate the perimeter of the triangle (perimeter = a + b + c).
side_a = float(input("enter length of side a of triangle: "))
side_b = float(input("enter length of side b of triangle: "))
side_c = float(input("enter length of side c of triangle: "))

perimeter_of_triangle = side_a + side_b + side_c
print("Perimeter of triangle:", perimeter_of_triangle)


#6. Get length and width of a rectangle using prompt. Calculate its area (area = length x width) and perimeter (perimeter = 2 x (length + width))
length = float(input("Enter length of rectangle: "))
width = float(input("Enter width of rectangle: "))

perimeter_of_rectangle = 2 * (length + width)
area_of_rectangle = length * width
print("Perimeter of Rectangle: ", perimeter_of_rectangle)
print("Area of Rectangle: ", area_of_rectangle)

#7. Get radius of a circle using prompt. Calculate the area (area = pi x r x r) and circumference (c = 2 x pi x r) where pi = 3.14.
radius = float(input("Enter radius of circle: "))
pi = 3.14
area = pi * (radius **2)
circumference = 2 * pi * radius

print(area)
print(circumference)

#8 Calculate the slope, x-intercept and y-intercept of y = 2x -2
#y=mx+b

m_value = 2
b_value = -2

# x-intercept: set y = 0 -> 0 = mx + b -> x = -b / m
x_intercept = (0 - b_value) / m_value
# y-intercept: set x = 0 -> y = m*0 + b -> y = b
y_intercept = (m_value * 0) + b_value
print('slope is: ', m_value)
print('x intercept: ', x_intercept)
print('y intercept: ', y_intercept)

#9 Slope is (m = y2-y1/x2-x1). Find the slope and [Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance#:~:text=In%20mathematics%2C%20the%20Euclidean%20distance,being%20called%20the%20Pythagorean%20distance.) between point (2, 2) and point (6,10) 
point_1 = (2,2)
point_2 = (6,10)

slope_of_two_points = (point_2[1] -point_1[1]) / (point_2[0] -point_1[0])
dist_between_points = math.dist(point_1, point_2)

print('slope of two points: ',slope_of_two_points)
print('distance between points: ',dist_between_points)

# 10. Compare the slopes in tasks 8 and 9.

print('is slope one and slope two the same',m_value == slope_of_two_points)

# 11. Calculate the value of y (y = x^2 + 6x + 9). Try to use different x values and figure out at what x value y is going to be 0.


x_val = float(input('enter x val: '))


value_of_y = (x_val**2+(6*x_val)+9)
print(value_of_y)
# y is 0 when x = -3, because x^2 + 6x + 9 = (x + 3)^2


# 12. Find the length of 'python' and 'dragon' and make a falsy comparison statement.
# Both have 6 letters, so checking that the lengths differ gives False
print('length of python and dragon is different: ', len('python') != len('dragon'))


# 13. Use _and_ operator to check if 'on' is found in both 'python' and 'dragon'
print('is on in both python and dragon', ('on' in 'python') and ('on'in'dragon'))


# 14. _I hope this course is not full of jargon_. Use _in_ operator to check if _jargon_ is in the sentence.
print('is jargon present in sentence', 'jargon' in 'I hope this course is not full of jargon')



# 15. There is no 'on' in both dragon and python

print('no "on" in dragon and python',('on'not in 'dragon')and('on' not in 'python'))


# 16. Find the length of the text _python_ and convert the value to float and convert it to string
py_length = len('python')
float_py_len =float(py_length)
string_py_len = str(float_py_len)
print(string_py_len)

# 17. Even numbers are divisible by 2 and the remainder is zero. How do you check if a number is even or not using python?
is_even_var = int(input('enter value to check if even: '))
is_even = ((is_even_var % 2) == 0)

print('is value even? :',is_even)


# 18. Check if the floor division of 7 by 3 is equal to the int converted value of 2.7.
floor_div = 7//3
print('is floor div of 7 //3 equal to int converted 2.7', floor_div == int(2.7))

# 19. Check if type of '10' is equal to type of 10
print(type('10') is type(10))

# 20. Check if int('9.8') is equal to 10
# int('9.8') on its own raises ValueError, because int() can't parse a decimal string.
# Converting to float first works: int(9.8) truncates to 9, so this prints False.
print(int(float('9.8')) == 10)

# 21. Write a script that prompts the user to enter hours and rate per hour. Calculate pay of the person?

hours = float(input('enter hours: '))
rate = float(input('enter pay rate: '))

total_pay = hours * rate

print('your weekly rate is:', total_pay)

# 22. Write a script that prompts the user to enter number of years. Calculate the number of seconds a person can live. Assume a person can live hundred years

no_of_years = int(input('enter number of years you have lived: '))


no_of_years_in_seconds = no_of_years*365*24*60*60

print('you have lived for ', no_of_years_in_seconds, 'seconds')


# 23. Write a Python script that displays the following table

# ```py
# 1 1 1 1 1
# 2 1 2 4 8
# 3 1 3 9 27
# 4 1 4 16 64
# 5 1 5 25 125
# ```

print(1,(1**0),(1**1),(1**2),(1 ** 3))
print(2,(2**0),(2**1),(2**2),(2 ** 3))
print(3,(3**0),(3**1),(3**2),(3 ** 3))
print(4,(4**0),(4**1),(4**2),(4 ** 3))
print(5,(5**0),(5**1),(5**2),(5 ** 3))
