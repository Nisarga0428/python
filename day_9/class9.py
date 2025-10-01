
# strong password or weak password
# 8 charecters
# has letters and digits
# atleast 1 special character
# string.punctuation() --> has all special characters --> before that import string

"""import string

password = input("Enter password: ")

has_letter = 
has_digit = 
has_special_character = 

if len(password) >= 8 and has_letter and has_digit and has_special_character:
    print("Strong Password")
else:
    print("Weak Password") """

# day of a weak finder --> input no. 1-7; handle invalid inputs, 1 is monday, make use of dict
days_of_week = {1: "Monday", 2: "Tuesday", 3: "Wednesday", 4: "Thursday", 5: "Friday", 6: "Saturday", 7: "Sunday"}
day_number = int(input("Enter a number (1-7) to find the day of the week: "))

"""if day_number in days_of_week: 
    print(f"The day is {days_of_week[day_number]}.") 
else: print("Invalid input! Please enter a number between 1 and 7.")""" # also valid code

days_of_week.get(day_number, "Inavlid input")
print(days_of_week.get(day_number, "Inavlid input"))

# ATM withdrawl problem --> withdrawl amount, account balance are inputs from user; 
# allow withdrawl of multiples of 100, 
# if withdrawl <= balance
# 10rs fee per transaction 
# print new balance otherwise error case scenarios

withdrawal_amt = float(input("Enter the amount to withdraw: "))
balance_amt = float(input("Enter your account balance: "))
fee = 10
if withdrawal_amt % 100 != 0:
    print("Error: Withdrawal amount must be a multiple of 100")
elif withdrawal_amt + fee > balance_amt:
    print("Error: Insufficient balance")
else:
    balance_amt = balance_amt - (withdrawal_amt + fee)

    print("Transaction successful")
    print("New balance is: ", balance_amt)

# thrift store
# premium customer = 15% off
# normal customer = no discount
# if premium customer, 5000 above = 25% off, if normal for 5000; 15% off
# user input customer names --> premium customer = 'Puneet' only and rest are normal customers

customer_name = input("Enter customer name: ")
total_shopping_bill = int(input("Enter total bill after shopping from thrift store: "))
premium_customer = 'Puneet'

if customer_name == premium_customer:
    if total_shopping_bill > 5000:
        discount = 25/100 
    else:
        discount = 15/100
else:
    if total_shopping_bill > 5000:
        discount = 15/100  
    else:
        discount = 0  

bill_after_discount = total_shopping_bill * (1 - discount)
print("Final bill to pay is: ", bill_after_discount)

# rock, paper, scissor
# user input --> string input of above
# choices list conataining above 
# import random --> random.choice(choices)
# output --> who is winner

import random
User_choice = input("Enter rock, paper or scissor: ").lower()
choices = ['rock', 'paper', 'scissor']
computer_choice = random.choice(choices)
print("Computer chooses: ", computer_choice)

if User_choice not in choices:
    print("Invalid choice! Please choose rock, paper, or scissors.")                                          
else:
    if User_choice == computer_choice:
        print("Its a tie")
    elif (User_choice == 'rock' and computer_choice == 'scissor') or (User_choice == "paper" and computer_choice == "rock") or (User_choice== "scissor" and computer_choice == "paper"):
        print("You win!")
    else:
        print("computer wins")


# or alternative

import random
User_rock_paper_scissor = input("Enter rock, paper or scissor: ")
choices = ['rock', 'paper', 'scissor']
computer_choice = random.choice(choices)
print("Computer chooses: ", computer_choice)

if User_rock_paper_scissor == computer_choice:
    print("draw")
elif (User_rock_paper_scissor, computer_choice) in [('rock','scissor'), ('paper', 'rock'), ('scissor', 'paper')]:
        print("user wins")
else:
        print("Computer wins")













