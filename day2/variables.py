#"Day 2: 30 Days of python programming"
#---------Level 1---------
first_name = 'Nikin'
last_name = 'Nanappan'
full_name = 'Nikin Thomas Nanappan'
country = 'India'
city = 'thrissur'
age = 27
year = 2026
is_married = False
is_true = True
is_light_on = True



print(first_name)
print(last_name)    
print(full_name)    
print(country)
print(city)
print(age)
print(year)
print(is_married)
print(is_true)
print(is_light_on)

first_name, last_name, country, age = 'Nikin', 'Nanappan', 'India', 27



#---------Level 2---------
#Check the data type of all your variables using the `type()` built-in function.
print(type(first_name))
print(type(last_name))
print(type(full_name))
print(type(country))
print(type(city))
print(type(age))
print(type(year))
print(type(is_married))
print(type(is_true))
print(type(is_light_on))

#Using the `len()` built-in function, find the length of your first name
print(len(first_name))

print(len(first_name) > len(last_name))

print(len(first_name) < len(last_name))

num_one = 5
num_two = 4

total = num_one + num_two
diff = num_two-num_one
product = num_two * num_one
division = num_one / num_two
remainder = num_two % num_one
exp = num_one ** num_two
floor_division = num_one // num_two

print(total)
print(diff)
print(product)
print(division)
print(remainder)
print(exp)
print(floor_division)

radius = 30
area_of_circle = 3.14 * radius ** 2
print(area_of_circle)
circum_of_circle = 2 * 3.14 * radius
print(circum_of_circle)

first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")
country = input("Enter your country: ")
age = input("Enter your age: ")
