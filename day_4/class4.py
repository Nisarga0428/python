
#strings

text = " python is a beautiful language"
print("length of text is:", len(text))
print("is 'is present in text:", 'is' in text)
print(" on 'is present in text:", 'on' in text)

#string slicing

sentence = "python is a beautiful language"
print(len(sentence))
print(sentence[0:6]) 
print(sentence[7])  #index value only"
print(sentence[0:5]) 
print(sentence[0:8])
print(sentence[7:9])
print(sentence[:11]) 
print(sentence[10:]) 
print(sentence[22:])
print(sentence[-8:])
print(sentence[-18:-9])
print(sentence[-18:-10])

#modifying strings

a = " Mango "
print(a.upper())
print(a.lower())
print(a.replace('M', 't'))
print(a.replace('Mango', 'Apple'))
 

b = "apple,banana,mango"
print(b.split(",")) #split string into list

c = " python is a beautiful language "
print(c.strip()) #removes leading and trailing spaces

