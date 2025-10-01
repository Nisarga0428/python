
# concatenate '30' 'days' 'of' 'python' to a single string variable

a = '30'
b = 'days'
c = 'of'
d = 'python'
final_string = a + ' ' + b + ' ' + c + ' ' + d #concatenation
print(final_string) #2/2

# concatenate 'coding' 'for' 'all' to a single string variable

a = 'Coding'
b = 'for'           
c = 'all'
final_string = a + ' ' + b + ' ' + c #concatenation
print(final_string) #2/2

# Declare a variable named company and assign it to an initial value "Coding For All".

company = "Coding For All"
print(company) #2/2

# print variable company using print()

print(company) #2/2

# print the length of the company string using len() method and print()

print(len(company)) #2/2

# change all the characters to uppercase letters using upper() method

print(company.upper()) #2/2

# change all the characters to lowercase letters using lower() method

print(company.lower()) #2/2

# use capitalize(), title(), swapcase() methods to format the value of the string Coding For All

print(company.capitalize()) #This method capitalizes only the first character of the entire string, All other characters in the string are converted to lowercase; It is suitable for ensuring a string starts with a capital letter, like at the beginning of a sentence. 
print(company.title()) #Converts the first character of each word to upper case
print(company.swapcase())   #Swaps cases, lower case becomes upper case and vice versa #2/2

# cut (slice) out the first word of Coding For All string.

print(company[0:6]) #2/2

# check if Coding For All string contains a word Coding using the method index, find or other methods

print(company.index('Coding')) #This method returns the lowest index of the substring if it is found in given string. If it's not found then it raises a ValueError.
print(company.find('Coding')) #This method returns the lowest index of the substring if it is found in given string. If it's not found it returns -1. #2/2

# find() -->	Searches the string for a specified value and returns the position of where it was found
# index() -->	Searches the string for a specified value and returns the position of where it was found
# rindex() --> Searches the string for a specified value and returns the last position of where it was found
# rfind() --> Searches the string for a specified value and returns the last position of where it was found

print()

# Replace the word coding in the string 'Coding For All' to Python.

print(company.replace('Coding', 'Python')) #2/2

# Change Python for Everyone to Python for All using the replace method or other methods.

NewString = 'Python for Everyone'
print(NewString.replace('Everyone', 'All')) #2/2

# split the string 'Coding For All' using space as the separator (split()) method

print(company.split(' ')) 

# facebook, google, microsoft, apple, ibm, oracle, amazon split the string at the comma

list_of_companies = 'facebook, google, microsoft, apple, ibm, oracle, amazon'
print(list_of_companies.split(',')) #2/2

# What is the character at index 0 in the string Coding For All

print(company[0]) #2/2

# What is the last index of the string Coding For All

print(len(company) - 1) #last index = length of string - 1
print(company[-1]) #2/2

# What character is at index 10 in "Coding For All" string

print(company[10]) #2/2

# Create an acronym or an abbreviation for the name 'Python For Everyone'

sentence = 'Python For Everyone'
acronym = sentence[0] + sentence[7] + sentence[11]
print(acronym) #2/2

# Create an acronym or an abbreviation for the name 'Coding For All'

sentence2 = 'Coding For All'
acronym2 = sentence2[0] + sentence2[7] + sentence2[11]
print(acronym2) #2/2

# Use index to determine the position of the first occurrence of C in Coding For All

print(company.index('C')) #2/2

# Use index to determine the position of the first occurrence of F in Coding For All

print(company.index('F')) #2/2

# Use rfind to determine the position of the last occurrence of l in Coding For All P

print(company.rfind('l')) #2/2

# Use index or find to find the position of the first occurrence of the word 'because' in the following sentence:
#  'You cannot end a sentence with because because because is a conjunction'

sentence3 = 'You cannot end a sentence with because because because is a conjunction'
print(sentence3.index('because')) #2/2

# Use rindex to find the position of the last occurrence of the word because in the following sentence:
# 'You cannot end a sentence with because because because is a conjunction'

print(sentence3.rindex('because')) 

# Slice out the phrase 'because because because' in the sentence

print(sentence3[31:54])

# Find the position of the first occurrence of the word 'because' in the following sentence:
# 'You cannot end a sentence with because because because is a conjunction'

print(sentence3.find('because'))

# Slice out the phrase 'because because because' in the sentence

print(sentence3[31:54]) #repeated question

# Does ''Coding For All' start with a substring Coding?

print(company.startswith('Coding'))
print(company.endswith('All')) #myref

#' Coding For All ', remove the left and right trailing spaces in the given string

print(company.strip())

# Which one of the following variables return True when we use the method isidentifier(): 
# 30DaysOfPython, thirty_days_of_python

Phrase1 = '30DaysOfPython'
Phrase2 = 'thirty_days_of_python'
print(Phrase1.isidentifier()) 
print(Phrase2.isidentifier())

# the following list contains the names of some python libraries:
# ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon'], join the list with a hash with space string.

python_libraries = ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']
print(' # '.join(python_libraries)) #2/2

# Use the new line escape sequence to separate the following sentences.
# I am enjoying this challenge.
# I just wonder what is next.   

Sentence_1 = "I am enjoying this challenge."
Sentence_2 = "I just wonder what is next."
print(Sentence_1 + '\n' + Sentence_2)

print("I am enjoying this challenge.\nI just wonder what is next.")

# Use a tab escape sequence to write the following lines.
# Name      Age     Country   City
# Asabeneh  250     Finland   Helsinki

print("Name\tAge\tCountry\tCity")
print("Asabeneh\t250\tFinland\tHelsinki")

# Use the string formatting method to display the following:
# radius = 10, area = 3.14 * radius ** 2, the area of a circle with radius 10 is 314.

radius = 10
area = 3.14 * radius ** 2
print("The area of a circle with radius {} is {}".format(radius, area))
print(f"The area of a circle with radius {radius} is {area}") #2/2