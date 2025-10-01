
# assignment operators

x = 6
x += 2
print(x)

x -= 1
print(x)

x *= 2
print(x)

x /= 2
print(x)

x //= 2
print(x)

x **= 2
print(x)

x %= 3
print(x)

# logical operators

a = 3>6
b = (2==2)
c = a and b
print(c)

d = a or b
print(d)

e = not(a)
print(e)

# identity operators

x = 4
y = 7
print(x is y)
print(x is not y)

# membership operators

s = [3, 5, 7, 9, 11, 'nis']
print(3 in s)
print(4 not in s)
print(9 in s)
print('nis' not in s)