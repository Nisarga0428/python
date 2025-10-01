
# # fibonacci series

# # n = int(input("Enter num: "))
# # a, b = 0, 1
# # while a <= n:
# #     print(a, end = " " )
# #     a, b = b, a + b
 
# # armstrong number ??

# n = int(input("Enter num: "))
# sum = 0
# temp = n
# while temp > 0:
#     digit = temp % 10
#     sum += digit ** 3
#     temp //= 10

# if sum == n:
#     print("Armstrong number")
# else:
#     print("Not an Armstrong number")


# # palindrome number using string but no loops

# num = int(input("Enter num: "))
# num_str = str(num)
# if num_str == num_str[::-1]:
#     print(True) 
# else:
#     print(False)


# # palindrome number by using extracting digits method


# num = int(input("Enter num: "))
# given_num = num
# reversed_num = 0

# while num > 0:
#     digit = num % 10
#     reversed_num = reversed_num * 10 + digit 
#     num = num // 10  
    
# if given_num == reversed_num:
#     print("Palindrome Number")
# else:
#     print("Not a Palindrome Number")

# Prime number - divisible by 1 and itself

# christmas tree pattern

n = int(input("Enter a number: "))
# for i in range(1, n+1):
#      print("  " * (n - i), end="") 
#      print("*   " * i) 

for i in range(1, n+1):
    stars = 2*i - 1
    space = n - i
    print(f" "*space+"*"*stars)

