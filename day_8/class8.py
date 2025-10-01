
# triangle

side1 = float(input("Enter first side: "))
side2 = float(input("Enter second side: "))
side3 = float(input("Enter third side: "))

if (side1+ side2 > side3) and (side1 + side3 > side2) and (side2 + side3 > side1):
    if side1 == side2 == side3:
        print("The triangle is Equilateral")
    elif side1 == side2 or side2 == side3 or side1 == side3:
        print("The triangle is Isosceles")
    else:
        print("The triangle is Scalene")


# vowel or consonant

char = input("Enter a single alphabet: ").lower()

if len(char) == 1 and char.isalpha():   
    if char in "aeiou":
        print(f"{char} is a vowel")
    else:
        print(f"{char} is a consonant")
else:
    print("Invalid input. Please enter a single alphabet.")

# first 100 units = 5rs/unit, next 100 units = 7rs/unit, 200 units = 10rs/unit

units_consumed = int(input("Enter no. of units consumed: "))

if units_consumed < 0:
    print("Units cannot be negative")
elif units_consumed == 0:
    electricity_bill = 0
elif units_consumed <= 100:
    electricity_bill = units_consumed * 5
elif units_consumed <= 200:
    electricity_bill = (100 * 5) + (units_consumed - 100) * 7
else:
    electricity_bill = (100 * 5) + (100 * 7) + (units_consumed - 200) * 10

if units_consumed >= 0:
    print("Total electricity bill is:", electricity_bill)






