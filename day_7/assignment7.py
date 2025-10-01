
# create an empty dictionary called dog

dog = {}

# Add name, color, breed, legs, age to the dog dictionary
 
dog = { "name": "Buddy", "color": "white", "breed": "Labrador", "legs": 4, "age": 3}
print(dog)

# create student dictionary and add first_name, last_name, gender , age, marital status, skills, country, city and address

Student_dictionary = {"First_name" : "Nisarga", "Last_name" : "Patil", "Gender" : "Female", "Age": 27, "MArital status" : "not married", "Skills" : ["python" , "NLP", "ML"] , "Country" : "India", "City" : "Bengaluru", "Address" : "Vijaynagar"}
print(Student_dictionary)

# length of student_dict

print(len(Student_dictionary))

# Check value of skills and check its data type

skills_of_Nisarga = Student_dictionary.get('Skills')
print(skills_of_Nisarga)
print(type(skills_of_Nisarga))

# modify skills by adding one/more skills

#Student_dictionary['Skills'] = ["Data visualisation", "AI"]
Student_dictionary["Skills"].extend(["SQL", "Data Visualization"])
print(Student_dictionary["Skills"])
print(Student_dictionary)

# get dictionary keys as a list

keys_list = list(Student_dictionary.keys())
print(keys_list)

# get dictionary values as a list

values_list = list(Student_dictionary.values())
print(values_list)

# change dictionary to a list of tuples using items() method

List_of_Tuples = list(Student_dictionary.items())
print(List_of_Tuples)

# delete one of the items in dictionary

Student_dictionary.popitem()
print(Student_dictionary)
print(len(Student_dictionary))

# delete one of the dictionaries

del dog
"""print(dog)"""

# LOOPS

# get 2 numbers from user input prompt --> if a>b, return a greater than b, if a<b; a is smaller than b else a is equal to b

num1 = int(input("Enter num1 : "))
num2 = int(input("Enter num2 : "))
if num1 > num2:
    print("{} is greater than {}".format(num1, num2))
elif num1 < num2:
    print("{} is smaller than {}".format(num1, num2))
else:
    print("{} is equal to {}".format(num1, num2))

# Write a code which gives grade to students accotding to their scores

marks = int(input("Enter student marks between 0 and 100: "))

if 80 <= marks <= 100:
    print("Student grade is A")
elif 70 <= marks <= 79:
    print("Student grade is B")
elif 60 <= marks <= 69:
    print("Student grade is C")
elif 50 <= marks <= 59:
    print("Student grade is D")
elif 0 <= marks <= 49:
    print("Student grade is F")
else:
    print("Invalid marks")

# Check if season is autumn, winter, spring or summer

# Get user input
month = input("Enter month: ").lower()

if month in ("september", "october", "november"):
    print("The season is Autumn")
elif month in ("december", "january", "february"):
    print("The season is Winter")
elif month in ("march", "april", "may"):
    print("The season is Spring")
elif month in ("june", "july", "august"):
    print("The season is Summer")
else:
    print("Invalid month entered")

# get user input age, if age>18 --> You are old enough to drive; if below 18, give feedback to wait for the missing amount of years

age = int(input("Enter your age: "))
if age >= 18:
    print("You are old enough to drive")
else:
    years_left = 18 - age
    print(f"You need to wait {years_left} more years to be able to drive.")

# Compare values of my_age and your_age using if..else. who is older?(me or you). use user input to get age as input. You can use
# a nested condition to print 'year' for 1 year difference in age , 'years' for bigger difference and a custom text 
# if my_age == your_age

my_age = int(input("Enter my age: "))
your_age = int(input("Enter your age: "))

if my_age > your_age:
    difference = my_age - your_age
    if difference == 1:
        print("I am older than you by 1 year.")
    else:
        print(f"I am older than you by {difference} years.")
elif your_age > my_age:
    difference = your_age - my_age
    if difference == 1:
        print("You are older than me by 1 year.")
    else:
        print(f"You are older than me by {difference} years.")
else:
    print("We are the same age") #1/2

# Person dictionary given below; feel free to modify it

person = {"First_name" : "Asabeneh", "Last_name" : "Yetayeh", "age" : 250, "country" : "Finland", "is_married" : True, 
          "skills" : ['Node', 'Python', 'MongoDB'], "address" : {'street' : 'Space street', 'zipcode': '02210'} }
print(person)

person['age'] = 28
person['Hobby'] = 'Drawing'
print(person)

# check if person dictionary has skills key, if so print put middle skil in the skills set

Skills_key_exist = 'skills' in person
print(Skills_key_exist)

skillSet = person.get("skills")

if skillSet:   
    middle_skill = skillSet[len(skillSet) // 2]
    print("Middle skillset:", middle_skill)
else:
    print("No skills found")

# Check if the person dictionary has skills key, if so check if the person has 'Python' skill and print out the result.

skillSet = person.get("skills")

if 'Python' in skillSet:  
    print("Python exists")
else:
    print("No Python")

# If a person skills has only JavaScript and React, print('He is a front end developer'), if the person skills has Node, 
# Python, MongoDB, print('He is a backend developer'), if the person skills has React, Node and MongoDB, 
# Print('He is a fullstack developer'), else print('unknown title') - for more accurate results more conditions can be nested!

if 'JavaScript' and 'React' in skillSet:
    print('He is a front end developer')
elif 'Node' and 'Python' and 'MongoDB' in skillSet:
    print('He is a backend developer')
elif 'React' and 'Node' and 'MongoDB' in skillSet:
    print('He is a fullstack developer')
else:
    print('unknown title') #2/2

# If the person is married and if he lives in Finland, print the information in the following format:
# Asabeneh Yetayeh lives in Finland. He is married.

if person["is_married"] and person["country"] == "Finland":
    print(f"{person['First_name']} {person['Last_name']} lives in {person['country']}. He is married.")

# fruits = ['banana', 'orange', 'mango', 'lemon']
# If a fruit doesn't exist in the list add the fruit to the list and print the modified list. 
#If the fruit exists print('That fruit already exist in the list')

fruits = ['banana', 'orange', 'mango', 'lemon']
Fruit_1 = str(input("Enter a fruit: "))

if Fruit_1 in fruits:
    print("That fruit already exist in the list")
else:
    fruits.append(Fruit_1)
    print("The modified list is: ", fruits)
