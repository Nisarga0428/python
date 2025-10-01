

# rock, paper, scissor
# user input --> string input of above
# choices list conataining above 
# import random --> random.choice(choices)
# output --> who is winner



# find if date is valid/not
# user input - date --> number, mmonth or year --> format your choice

day = int(input("Enter day: "))
month = int(input("Enter month: "))
year = int(input("Enter year: "))

if year >= 1:  
    if 1 <= month <= 12:  
        if month in [1, 3, 5, 7, 8, 10, 12]: # 31-day months
            if 1 <= day <= 31:
                print("Valid Date")
            else:
                print("Invalid Date")
        elif month in [4, 6, 9, 11]: # 30-day months
            if 1 <= day <= 30:
                print("Valid Date")
            else:
                print("Invalid Date")
        else:   # For february
            if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):   # for leap year validation4
                if 1 <= day <= 29:
                    print("Valid Date")
                else:
                    print("Invalid Date")
            else:
                if 1 <= day <= 28:
                    print("Valid Date")
                else:
                    print("Invalid Date")
    else:
        print("Invalid Date")
else:
    print("Invalid Date")

# leap year or not


year = int(input("Enter year: "))

if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    print("Leap Year")
else:
    print("Not Leap Year")







