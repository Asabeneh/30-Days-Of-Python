#Day 2: 30 Days of Python Programming

first_name = 'Jeremy'
last_name = 'Carlos'

full_name = first_name + ' ' + last_name
print(full_name)

Country = 'Australia'
city = 'Sydney'
age = 29
year = 2026
Married = False
is_true = True
is_light_on = False

is_boy,has_a_dog,employed, num_of_children = True, False, False, 0


print(num_of_children)


print(type(first_name), type(last_name), type(full_name), type(Country), type(city), type(age), type(year), type(Married), type(is_true), type(is_light_on), type(is_boy), type(has_a_dog), type(employed), type(num_of_children))

print(len(first_name))
print(len(first_name) - len(last_name))
num_one = 5
num_two = 4
totalAdd = num_one + num_two
print(totalAdd)

diff = num_one - num_two
print(diff)

product = num_one * num_two
print(product)

divison = num_one / num_two
print(divison)

modulus = num_one % num_two
print(modulus)

floor_division = num_one // num_two
print(floor_division)

variable_exp = num_one ** num_two
print(variable_exp)

variable_floor_div = num_one // num_two
print(variable_floor_div)

pi = 3.14
radius = 30
area_of_circle = pi * radius ** 2
print(area_of_circle)


_circum_of_circle = 2 * pi * radius
print(_circum_of_circle)


first_Name, last_Name, country, city, age, is_married, year = (input('First Name: '), input('Last Name: '), input('Country: '), input('City: '), int(input('Age: ')), bool(input('Are you married? (True/False): ')), int(input('Year: ')))
print(first_Name, last_Name, country, city, age, is_married, year)