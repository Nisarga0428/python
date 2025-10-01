
#  Input a number n and find the sum of numbers from 1 to n.

n = int(input("Enter a number: "))
total = 0
for i in range(1, n + 1):
    total += i
print("Sum is: ", total)

# Input a number and print its multiplication table up to 10.

n = int(input("Enter a number: "))
for i in range(1, 11):
    print(n, "x", i, "=", n * i)

# Take an integer and print its digits in reverse order.

n = int(input("Enter a number: "))
s = str(n)
for s in s[::-1]:
    print(s)


# Count how many digits are in a given number using a loop.

# floor division(//) by 10, also modulus (%) by 10

n = int(input("Enter a number: "))
s = str(n)
count = 0
for digit in s:
    count += 1
print("Number of digits:", count)

# Find the sum of all digits of a given number.

n = int(input("Enter a number: "))
s = str(n)
sum_digits = 0
for digit in s:
    sum_digits += int(digit)

print("Sum of digits:", sum_digits)

# Generate a random number (1–20). Keep asking the user to guess until correct.

# import random
# rangeOfNumbers = range(1,21)
# user_num = int(input("Enter a number between 1 and 25"))
# random_choice = random.choice(range(1,26))
# print("random number is: ", random_choice)
# for random_choice in random_choice:
#     if user_num == random_choice:
#         print('random number is:', random_choice)

import random
secret = random.randint(1, 20)
while True:
    guess = int(input("Guess a number between 1 and 20: "))
    if guess == secret:
        print("correct, number was:", secret)
        break

 








    


