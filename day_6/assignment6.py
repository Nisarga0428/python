
# create an empty tuple

Empty_tuple = ()
print("Empty tuple:", Empty_tuple) #2/2

# Create tuple consisting of your sisters and brother

sisters = ('Sharanya', ' Meghana', 'Shruti' )
brothers = ('Ratan', 'Rakshit', 'Jayant')
print("Sisters tuple:", sisters)
print("Brothers tuple:", brothers) #2/2

# join brothers and sisters tuples and assign it to siblings

siblings = sisters + brothers
print("Siblings tuple:", siblings) #2/2

# How many siblings do you have?

print("No. of siblings are: ", len(siblings)) #2/2

# modify siblings tuple and add the name of your father & mother and assign it to family_members

family_members = siblings + ("Meghana", "VNP")
print("Family members are: ",family_members) #2/2

#### method 2 --> converting tuple to list

Family_members = list(siblings) 
Family_members.append("Meghana") 
Family_members.append("VNP")
print(Family_members) #2/2

# Unpack siblings and parents from family_members

(Sharanya, Meghana, Shruti, Ratan, Rakshit, Jayant, Meghana, VNP) = Family_members
print(Sharanya)
print(Meghana)
print(Shruti)
print(Ratan)
print(Rakshit)
print(Jayant)
print(Meghana)
print(VNP) #0/2

# create fruits, vegetables and animal products tuples. join three tuples and assign to variable --> food_stuff_tp

fruits = ('mango', 'banana', 'watermelon')
vegetables = ('carrot', 'brinjal', 'cucumber')
animal_product = ('milk', 'eggs', 'ghee')
food_stuff_tp = fruits + vegetables + animal_product
print(food_stuff_tp) #2/2

# change food_stuff_tp tuple to food_stuff_It list

food_stuff_It = list(food_stuff_tp)
print(food_stuff_It) #2/2

# slice out middle item/s from food_stuff_tp tuple or list

middle_item = middle = food_stuff_It[len(food_stuff_It) // 2]
print("Middle item: ", middle_item) #2/2

# slice out first three items and last three items from list

print("First three items are: ", food_stuff_It[0:3])
print("LAst three items are : ", food_stuff_It[6:9]) #2/2

# Delete the food_stuff_tp tuple completely

del food_stuff_tp 
"""print(food_stuff_tp)""" #2/2

# check if item exists or not in
# nordic_countries = ('Denmark', 'Finland','Iceland', 'Norway', 'Sweden')

nordic_countries = ('Denmark', 'Finland','Iceland', 'Norway', 'Sweden')
Does_Estonia_exist = 'Estonia' in nordic_countries
print(Does_Estonia_exist)
Does_Iceland_exist = 'Iceland' in nordic_countries
print(Does_Iceland_exist) #2/2

# Exercises LEVEL 1

# length of set of it_companies

it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'}
print("Length of IT comapnies is ", len(it_companies)) #2/2

# Add 'Twitter' to it_comapnies

it_companies.add('Twitter')
print(it_companies) #2/2

# insert multiple IT companies at once to the set it_companies

it_companies.update(['Capgemini', 'Infosys', 'Accenture'])
print("After adding multiple companies:", it_companies) #2/2

# Remove one of the companies from the set it_companies

it_companies.remove('Microsoft')
print(it_companies) #2/2

# Difference between remove and discard

it_companies.remove('Google')
print(it_companies)
it_companies.discard('IBM')
print(it_companies) #2/2

#it_companies.remove('Google')
it_companies.discard('Google') #2/2

# Note: If the item to remove does not exist, remove() will raise an error.
# Note: If the item to remove does not exist, discard() will NOT raise an error.

# Exercises LEVEL 2

# Join A and B
# A = {19, 22, 24, 20, 25, 26}
# B = {19, 22, 20, 25, 26, 24, 28, 27}

A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}

C = A.union(B)
print(C)

# find A intersection B

D = A.intersection(B)
print(D)

# Is A a subset of B

E = A.issubset(B)
print("A subset of B ? ", E)

# Are A and B disjoint sets
# The isdisjoint() method returns True if none of the items are present in both sets, otherwise it returns False.

F = A.isdisjoint(B)
print("Are A and B disjoint sets ? ", F)

# Join A with B and B with A

A_with_B = A.union(B)
B_with_A = B.union(A)
print("A with B is : ", A_with_B)
print("B with A is: ", B_with_A) #2/2

# What is the symmetric difference between A and B]
G = A.symmetric_difference(B)
print("Symmtric difference between A and B is ", G) #2/2

# Return a set that contains all items from both sets, except items that are present in both sets

# Delete the sets completely

del A
del B

"""print(A)
print(B)"""

# Exercise LEVEL 3

# Covert the ages to a set and compare the length of the list and set, which one is bigger?

age = [22, 19, 24, 25, 26, 24, 25, 24]

age_set = set(age)
print(age_set)

print("Length of age list is: ", len(age))
print("Length of age set is: ", len(age_set))

print("List is bigger -->  ", len(age)>len(age_set))

# Explain difference between datatypes: string, list, tuple, set

#STRING - for storing and manipulating text --> sentences or text data
s = "hello"
print(s[0])   
#s[0] = "H"  #Error

#LIST - when you need an ordered, changeable collection of items --> to add, remove, or modify items
my_list = [1, 2, 3, "apple"]
my_list.append("banana")  
my_list[0] = 100    
print(my_list)      

#TUPLE - when you want an ordered collection that should not change --> for fixed data (coordinates, config values, constants)
my_tuple = (1, 2, 3, "apple")
print(my_tuple[1])   
# my_tuple[1] = 200  # Error (tuples are immutable)

#SET - when you want a collection of unique, unordered items --> for removing duplicates
my_set = {1, 2, 3, 3, "apple"}
print(my_set)  
my_set.add("banana") 
#my_set[1] = {4} #Error (unordered elements)

# "I am a teacher and I love to inspire and teach people "
# How many unique words have been used in this sentence? use split methods and get the unique words

Sentence = "I am a teacher and I love to inspire and teach people"
words = Sentence.split()
unique_words = set(words)
print("Unique words:", unique_words)
print("No. of unique words are  ", len(unique_words)) #2/2