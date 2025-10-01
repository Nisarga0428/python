
#LISTS

a = 1, 2, 3
a = list(a)
print(a)

length = len(a)
print(length)
print()

x = 'apple', 4, True, 40.6, {'car': 'BMW', 'color': 'red'}
x = list(x)
print(x)
print(type(x))
#string formatting
print('I have {} apples and {} bananas'.format(3, 4))

print(x[0])
print(x[-1])
print(x[1:4])
print(x[2:3])

#mutable --> lists - can be modified

y = ['apple', 'banana', 'cherry']
y[0] = 'kiwi'
print(y)

fruits = len(y)
print(y[fruits - 1])
y[fruits - 1] = 'pineapple'
print(y)

DoesExist = 'pineapple' in y
print(DoesExist)

doesNotExist = 'pomo' in y
print(doesNotExist)

y.append('orange')
print(y)

y.insert(3, 'grapes')
print(y)

y.remove('banana')
print(y)

y.pop()
print(y)

y.pop(2)
print(y)

y.clear()
print(y)

list1 = [3, 1, 4, 2]
list2 = list1.copy()
print(list2)

list3 = ['a', 'b', 'c']
list4 = list3 + list2
print(list4)

list4 = [11, 22, 33, 44]
list5 = [{'name': 'John'}, {'age': 25}]
list6 = list4 + list5
print(list6)

list4.extend(list5)
print(list4)

z = [2, 4, 5, 4]
z.count(4)
print(z.count(4))

fruits = ['banana', 'banana', 'orange', 'mango', 'lemon']
print(fruits.index('banana')) 

fruits.reverse()
print(fruits)

fruits.sort()
print(fruits)

n = [1, 3, 2, 8, 5, 4]
n.sort()
print(n) #ascending order

n.sort(reverse=True)
print(n) #descending order

floatNum = [1.1, 2.3, 4.5, 3.6]
floatNum.sort()
print(floatNum)



