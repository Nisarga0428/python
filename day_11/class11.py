
# # LOOPS

# # while loop
# # syntax - while condition:
#             # your code --> no. of iterations unknown

# count = 0
# while count < 5:
#     print(count)
#     count += 1


# count = 0
# while count < 5:
#     print(count)
#     count += 1
# else:
#     print(count)

# # for loop
# # syntax:   below --> no. of iterations known == length of the defined list

# numbers = [1,2,3,4,5]
# for num in numbers:
#     print(num)

# # to exit out of the loop --> we use 'break' and to continuw to the next one --> 'continue'

# count = 0
# while count < 5:
#     print(count)
#     count += 1
#     if count == 3:
#         break


# # with continue

# count = 0
# while count < 5:
#     if count == 3:
#         count += 1
#         continue
#     print(count)
#     count += 1

# # for loop for string

# language = 'python'
# for i in language:
#     print(i)
        
# # range 

# for i in range(10):
#     print(i)

# l = 'python'
# for l in range(len(l)):
#     print(l)

# x = 'python for programming'
# for x in range(len(x)):
#     print(x)

# range(0, 9, 2) # start, end, step size --> 0 -start, 9 - end, 2 - stepsize
# print(list(range(0, 9, 2)))

# language = 'python'
# for i in range(len(language)):
#     print(language[i])
#     if i == 3:
#         break


# # using while loop --> print 0 -10

# count = 0
# while count < 11:
#     count += 1
#     print(count)


# # print 10 - 0

# count = 10
# while count > -1:
#     count -= 1
#     print(count)

# # print even numbers from 0 -10

# count = 1
# while count <= 10:
#     if (count % 2 == 0):
#         print(count)
#     count += 1

# # print odd numbers from 0 -10

# count = 1
# while count <= 10:
#     if (count % 2 != 0):
#         print(count)
#     count += 1

# # take input from user --> ex 2 
# # o/p -->   #
#             ##


# # 0/p  -- opp pattern from above

num = int(input("Enter a number: "))
while num in range(1, num+1):
    print("#" * num)
    num -= 1


# usually range is used in for loop, not in while loop


# nested loops

a = [1, 2, 3, 4]
b = ['a', 'b', 'c', 'd']
c = ['#']
for i in a:
    for j in b:
        for k in c:
            print(i,j,k)





