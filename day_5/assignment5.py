
# declare an empty list

Empty_list = []

# declare list with more than 5 elements

List_cars = [ 'hyundai', 'maruti', 'ford', 'BMW', 'MG', 'skoda' ]
print(List_cars)

# find length of list

print(len(List_cars))

# get first, middle and last item of the list

firstItem = List_cars[0]
middleItem = List_cars[len(List_cars)//2]
lastItem = List_cars[-1]
print(firstItem, middleItem, lastItem)

""" print(List_cars[0] + ', ' + List_cars[2] + ', ' + List_cars[3] + ', ' +  List_cars[5]) """

# declare list of mixed_data_types; put your name, age, height, marital status, address

mixed_data_types = ['Nisarga',  26, 165.0, 'Not married', 'Address:' 'Attiguppe']
print(mixed_data_types)

# declare a list variable named IT_companies and assign initial values facebook, google, microsoft, apple, IBM, oracle, amazon

it_companies = ['Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon']

# print list

print(it_companies)

# print no. of comapnies in the list

print("The number of companies in the list are ", len(it_companies))

# print first, middle and last company

first = it_companies[0]
middle = it_companies[len(it_companies) // 2]
last = it_companies[-1]

print("First company:", first)
print("Middle company:", middle)
print("Last company:", last)

# print list after modifying one of the companies in it_companies

it_companies[0] = 'Capgemini'
print(it_companies)

# add an IT company to it_companies

it_companies.append('Accenture')
print(it_companies)

# insert an IT company in middle of the it_companies

it_companies.insert(4, 'Infosys')
print(it_companies)

# change one of the company names in the list to uppercase

it_companies[2] = it_companies[2].upper()
print(it_companies)

# join the it_companies with a string '#;'

result = ' #; '.join(it_companies)
print(result)

# check if certain company exists in it_companies

Does_exist = 'Google' in it_companies
print(Does_exist)

Does_not_exist = 'PwC' in it_companies
print(Does_not_exist)

# sort the list

it_companies.sort()
print(it_companies)

# reverse the list in descending order using reverse() method

it_companies.reverse()
print(it_companies)

# slice out first 3 companies from the list

print(it_companies[0:3])

# Slice out the last 3 companies from the list

print(it_companies[6:9])

# slice out middle IT company/companies from the list

print(it_companies[4:5])

# Remove first IT company from list

it_companies.remove('Oracle')
print(it_companies)

# remove middle IT company/companies from the list

it_companies.remove('Capgemini')
print(it_companies)

# remove last IT comapny from list

it_companies.pop()
print(it_companies)

# remove all IT comoanies from list

it_companies.clear()
print(it_companies)

# destroy IT companies list

del it_companies
"""print(it_companies) """

# list of 10 student ages --> 19, 22, 19, 24, 20, 25, 26, 24, 25, 24

StudentAgeList = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]

# sort the list and find min and max age

StudentAgeList.sort()
print(StudentAgeList)

print(min(StudentAgeList))
print(max(StudentAgeList))

# add min and max age. again to the list

StudentAgeList.append(19)
StudentAgeList.append(26)
print(StudentAgeList)

# Find median age (one middle item or two middle items divided by 2)

StudentAgeList.sort()
Length_StudentAgeList = len(StudentAgeList)
print(Length_StudentAgeList)

medianAge = (StudentAgeList[(Length_StudentAgeList - 1) // 2] + StudentAgeList[Length_StudentAgeList // 2]) / 2
print("Median age:", medianAge)

# find the average age

AverageAge = sum(StudentAgeList) / Length_StudentAgeList
print("Average age is ", AverageAge)

# Find range of ages

Range_of_ages = max(StudentAgeList) - min(StudentAgeList)
print("Range of ages is ", Range_of_ages)

# compare value of (min-average) and (max-average) using abs() method

Diff_Min_avg = abs(min(StudentAgeList) - AverageAge)
Diff_Max_avg = abs(max(StudentAgeList) - AverageAge)
print("Difference of (min-avg) and Difference of (max-avg) are {} and {}".format(Diff_Min_avg, Diff_Max_avg))

# countries list ['China', 'Russia', 'USA', 'Finland', 'Sweden', 'Norway', 'Denmark']
# find middle conutries

Countries_List = ['China', 'Russia', 'USA', 'Finland', 'Sweden', 'Norway', 'Denmark']
print(len(Countries_List))
Middle_country = Countries_List[3]
print("Middle country is ", Middle_country)

# Divide countries into 2 equal lists, if not even; one more country to first half

first_half = Countries_List[: (len(Countries_List) + 1) // 2]
second_half = Countries_List[(len(Countries_List) + 1) // 2 :]

print("First half:", first_half)
print("Second half:", second_half)

# Unpack first 3 countries and the rest are scandic countries

First_three_countries = Countries_List[:3]
Scandic_Countries = Countries_List[-4:]
print(First_three_countries)
print(Scandic_Countries)