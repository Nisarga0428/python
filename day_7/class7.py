
 #DICTIONARIES

dict ={"name" : 'Nis', "age" : 25, "IS_married" : False, "address": { "place": "Bengaluru", "Area": "vijaynagar"}, "skills": ["python", 'AI'    ] }
print(dict)
print(type(dict))

print(len(dict))

print(dict['name'])
print(dict['age'])

print(dict.get('name'))

# how to access a dict value inside a dict
# how to append element in the list in the dictionary

dict['Job'] = 'Data Scientist'
print(dict)

dict['name'] = 'Sheru'
print(dict)

dict1 =  'name' in dict
print(dict1)

dict ={"name" : 'Nis', "age" : 25, "IS_married" : False}
dict.popitem( )
print(dict)
                
a = dict.items()
print(a)
print(type(a))

dict.clear()
print(dict)


dict2 ={"name" : 'Nis', "age" : 25, "IS_married" : False}
print(dict2)
dict3 = dict2.copy()
print(dict3)

a = dict3.keys()
print(a)
b = dict3.values()
print(b)

# CONDITIONAL STATEMENT

#if, elif, else

x = 6
if x>0:
    print("Positive number")
elif x==0:
    print("it is zero")
else:
    print("negative number")


#nested if

y = 5
if y > 2:
    if y % 2 == 0:
        print("even")
    else:
        print("odd")
else:
    print(" not a positive number ")


# if condition and logical operators

z = 8
if z > 1 and z < 6:
    print("number is in between 1 and 6")
else:
    print(" its not")

num = -4
if num > 0 and num % 2 == 0:
    print("positive and even number")
elif num > 0 and num % 2 != 0:
    print(" positive and odd")
elif num < 0:
    print("Negative number ")

# conditional statements and logical operators

name = "Nisarga"
No_of_cars = 1
two_wheelers = 4
if No_of_cars <= 2 or two_wheelers == 3:
    print("Parking space alloted")
else:
    print("No parking space")


