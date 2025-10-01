

dict ={"name" : 'Nis', "age" : 25, "IS_married" : False, "address": { "place": "Bengaluru", "Area": "vijaynagar"}, "skills": ["python", 'AI'    ] }
print(dict)
dict1 =  'name' in dict
print(dict1)

fruits = ['banana', 'orange', 'mango', 'lemon']
Fruit_1 = str(input("Enter a fruit: "))

if Fruit_1 in fruits:
    print("That fruit already exist in the list")
else:
    fruits.append(Fruit_1)
    print("The modified list is: ", fruits)


