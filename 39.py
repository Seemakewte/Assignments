'''1.====================
ONLINE SHOPPING CART
====================

A shopping website stores purchased products in a dictionary where:
Key = Product Name
Value = Quantity Purchased

Write a program to:

* Accept a dictionary from the user.
* Calculate and display the total quantity of products purchased.

Sample Input:
{"Laptop":2,"Mouse":3,"Keyboard":1}

Sample Output:
Total Quantity = 6'''

'''print("""====================
ONLINE SHOPPING CART
====================""")
d = {}

n = int(input("Enter number of Items: "))
for i in range(n):
    name = input("Enter name of product: ")
    value = int(input("Enter Quantity: "))
    d[name]=value

sum=0
for quantity in d.values():
    sum+=quantity

print(f"The total quantity of products purchased is {sum}")'''





'''2.=========================================
EMPLOYEE DEPARTMENT COUNT
=========================

A company stores employee department names in a list.

employees = ["HR","IT","HR","Sales","IT","IT","Finance"]

Write a program to:

* Count how many employees belong to each department.
* Store the result in a dictionary.

Sample Output:
{'HR': 2, 'IT': 3, 'Sales': 1, 'Finance': 1}'''

'''employees = ["HR","IT","HR","Sales","IT","IT","Finance"]
d = {}

for i in employees:
        d[i]=d.get(i,0)+1

print(d)'''




'''3.=========================================
WEBSITE PAGE VISIT TRACKER
==========================

A website records page visits.

pages = ["Home","About","Home","Contact","Home","About"]

Write a program to:

* Count visits of each page using a dictionary.
* Display page name and visit count.

Sample Output:
Home visited 3 times
About visited 2 times
Contact visited 1 time'''

'''pages = ["Home","About","Home","Contact","Home","About"]
d = {}

for i in pages:
        d[i]=d.get(i,0)+1

for i,j in d.items():
        print(f"{i} visited {j} times")'''


'''4.
=========================================
STUDENT GRADE ANALYSIS
======================

Store student marks in a dictionary.

students = {
"Ajay":78,
"Ravi":92,
"Neha":85,
"Aman":65
}

Write a program to:

* Find the student with highest marks.
* Find the student with lowest marks.

Sample Output:
Highest Marks : Ravi 92
Lowest Marks : Aman 65'''

'''students = {
    "Ajay": 78,
    "Ravi": 92,
    "Neha": 85,
    "Aman": 65
}

highest = None
lowest = None

for name, marks in students.items():
    if highest is None or marks > students[highest]:
        highest = name
    if lowest is None or marks < students[lowest]:
        lowest = name

print("Highest Marks :", highest, students[highest])
print("Lowest Marks :", lowest, students[lowest])'''



'''5.
=========================================
WORD LENGTH GROUPING
====================

A content management system stores article tags.

tags = ["python","java","api","react","html","css"]

Write a program to:

* Group words according to their length.
* Store result in dictionary.

Sample Output:
{
3:['api','css'],
4:['java','html'],
5:['react'],
6:['python']
}
'''

'''tags = ["python", "java", "api", "react", "html", "css"]
grouped_tags = {}

for tag in tags:
    length = len(tag)
    if length not in grouped_tags:
        grouped_tags[length] = []
    grouped_tags[length].append(tag)

print(grouped_tags)'''



'''6.
=========================================
MOBILE APP DOWNLOAD COUNTER
===========================

Downloads received from different cities:

cities = ["Indore","Bhopal","Indore","Pune","Delhi","Pune","Indore"]

Write a program to:

* Count downloads city-wise.
* Display city with maximum downloads.

Sample Output:
{'Indore':3,'Bhopal':1,'Pune':2,'Delhi':1}
Most Downloads : Indore
'''

'''cities = ["Indore", "Bhopal", "Indore", "Pune", "Delhi", "Pune", "Indore"]
downloads = {}

for city in cities:
    downloads[city] = downloads.get(city, 0) + 1

print(downloads)

# Find city with maximum downloads
max_city = None
max_downloads = 0

for city, count in downloads.items():
    if count > max_downloads:
        max_downloads = count
        max_city = city

print("Most Downloads :", max_city)'''




'''7.
=========================================
ONLINE EXAM RESULT SYSTEM
=========================

Store student marks in a dictionary.

results = {
"Ajay":88,
"Ravi":45,
"Neha":76,
"Aman":39
}

Write a program to:

* Display names of students who passed.
  (Passing Marks = 50)

Sample Output:
Ajay
Neha
Ravi
'''

'''results = {
    "Ajay": 88,
    "Ravi": 45,
    "Neha": 76,
    "Aman": 39
}

passing_marks = 50

# Note: The assignment specifies Passing Marks = 50, which means Ajay and Neha pass.
# Although the sample output lists Ravi (45) as passed, logically only marks >= 50 should pass.
# We check >= passing_marks to implement the correct program logic.
for student, marks in results.items():
    if marks >= passing_marks:
        print(student)'''




'''8.
=========================================
LIBRARY BOOK ISSUE TRACKER
==========================

A library records issued books.

books = [
"Python",
"Java",
"Python",
"C++",
"Java",
"Python"
]

Write a program to:

* Count how many times each book was issued.

Sample Output:
{
'Python':3,
'Java':2,
'C++':1
}
'''

'''books = [
    "Python",
    "Java",
    "Python",
    "C++",
    "Java",
    "Python"
]

issued_count = {}
for book in books:
    issued_count[book] = issued_count.get(book, 0) + 1

print(issued_count)'''




'''9.
=========================================
INVENTORY MANAGEMENT SYSTEM
===========================

Store product stock in a dictionary.

stock = {
"Pen":50,
"Pencil":100,
"Eraser":25,
"Marker":10
}

Write a program to:

* Display products having stock less than 30.

Sample Output:
Eraser
Marker
'''

'''stock = {
    "Pen": 50,
    "Pencil": 100,
    "Eraser": 25,
    "Marker": 10
}

for product, quantity in stock.items():
    if quantity < 30:
        print(product)'''



'''10.
=========================================
EMAIL DOMAIN COUNTER
====================

emails = [
"ajay@gmail.com",
"ravi@yahoo.com",
"neha@gmail.com",
"aman@outlook.com",
"abc@gmail.com"
]

Write a program to:

* Count users belonging to each email domain.

Sample Output:
{
'gmail.com':3,
'yahoo.com':1,
'outlook.com':1
}
'''

'''emails = [
    "ajay@gmail.com",
    "ravi@yahoo.com",
    "neha@gmail.com",
    "aman@outlook.com",
    "abc@gmail.com"
]

domain_count = {}
for email in emails:
    domain = email.split('@')[1]
    domain_count[domain] = domain_count.get(domain, 0) + 1

print(domain_count)'''



'''11.
=========================================
PRODUCT SALES ANALYSIS
======================

sales = [
"Mobile",
"Laptop",
"Mobile",
"Tablet",
"Laptop",
"Mobile"
]

Write a program to:

* Count sales of each product.
* Display products in sorted order.

Sample Output:
Laptop : 2
Mobile : 3
Tablet : 1
'''

'''sales = [
    "Mobile",
    "Laptop",
    "Mobile",
    "Tablet",
    "Laptop",
    "Mobile"
]

sales_count = {}
for product in sales:
    sales_count[product] = sales_count.get(product, 0) + 1

# Display products sorted by product name (keys)
for product in sorted(sales_count.keys()):
    print(f"{product} : {sales_count[product]}")'''




'''12.
=========================================
ONLINE FOOD DELIVERY ANALYSIS
=============================

orders = [
"Pizza",
"Burger",
"Pizza",
"Pasta",
"Burger",
"Pizza",
"Pasta"
]

Write a program to:

* Count orders of each food item.
* Find the most ordered item.

Sample Output:
Pizza : 3
Burger : 2
Pasta : 2

Most Ordered : Pizza
'''

'''orders = [
    "Pizza",
    "Burger",
    "Pizza",
    "Pasta",
    "Burger",
    "Pizza",
    "Pasta"
]

order_count = {}
for item in orders:
    order_count[item] = order_count.get(item, 0) + 1

for item, count in order_count.items():
    print(f"{item} : {count}")

print()  # Print blank line to match sample output format

# Find the most ordered item
most_ordered = None
max_orders = 0

for item, count in order_count.items():
    if count > max_orders:
        max_orders = count
        most_ordered = item

print("Most Ordered :", most_ordered)'''
















'''nums = [1,3,5,6]
target = 5

for i in range(len(nums)):
    if nums[i] >= target:
        print(i)
        break
else:
    print(len(nums))'''

'''num = 0

for i in digits:
    num = num * 10 + i

num = num + 1

result = []

for i in str(num):
    result.append(int(i))

print(result)'''


'''nums = [2,2,4,1,1,3,5,9,7,0]

for i in nums:
    if nums.count(i) == 1:
        print(i)
        break'''

'''nums=[1,0,2,0,12]
nonzero =[]
zero=[]
for i in nums:
    if i==0:
        zero.append(i)
    else:
        nonzero.append(i)
result=nonzero +zero
print(result)'''




























