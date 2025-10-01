
a = (1,2,3)
a = tuple(a)
print(a)

b = [3,5,6,7]
b = tuple(b)
print(b)


c = (6,7,8,9)
c = set(c)
print(c)


c.add('3')
print(c)

#a.update([1,2,3])
print(a)


e = [2, 3, 3, 4, 3, 1, 8, 9]
e = set(e)
print(e)

f = {2, 3, 4, 5}
g = {1, 2, 8, 4, 6}
f = f.union(g)
print(f)

i = {'a', 'g', 't'}
j = {'a', 'v'}
i.union(j)
print(i)
print(j)

f = f.intersection(g)
print(f)

