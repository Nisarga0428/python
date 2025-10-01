 # Write an example for different Python data types such as Number(Integer, Float, Complex), String, Boolean, List, Tuple, Set and Dictionary.

a = 4                      
b = 3.4                     
c = 2 + 3j                 
d = 'Nisarga'               
e = True                    
f = [3, 4, 5, 6, 'x']      
g = (1, 4, 8)               
h = {9, 8, 7, 8}            
i = {"name": "Nisarga", "age": 26}  

print(type(a))
print(type(b))
print(type(c))
print(type(d))                  
print(type(e))
print(type(f))
print(type(g))
print(type(h))
print(type(i))

# Find an Euclidian distance between (2, 3) and (10, 8)

x = [2, 3]
y = [10, 8]

"""print(x[0])
print(y[0])
print(x[1])
print(y[1])"""


Euclidean_distance = ((x[0] - y[0])**2 + (x[1] - y[1])**2)**0.5
#Euclidean_distance = ((x[1] - y[1])**2 + (x[2] - y[2])**2)**0.5


#Euclidean_distance = ((2 - 10)**2 + (3 - 8)**2)**0.5

print(Euclidean_distance)




