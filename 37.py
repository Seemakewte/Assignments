'''=====================================================================
QUESTION 1: EMPLOYEE SALARY ANALYSIS
====================================

A company wants to store employee details and generate salary reports using NamedTuple.

Fields:
emp_id, emp_name, department, salary

Requirements:

1. Read N employee details from the user and store them in a list of NamedTuples.

---

2. Display all employee details.

---

3. Find and display the employee with the highest salary.

---

4. Find and display the employee with the lowest salary.

---

5. Calculate and display the average salary of all employees.

---

6. Accept a department name from the user and display all employees belonging to that department.

---

Test Case:

Input:
Enter number of employees: 4

101 Rahul IT 50000
102 Priya HR 45000
103 Amit IT 70000
104 Neha Finance 60000

Enter department: IT

Expected Output:
Highest Salary Employee:
103 Amit IT 70000

Lowest Salary Employee:
102 Priya HR 45000

Average Salary:
56250.0

Employees in IT Department:
101 Rahul IT 50000
103 Amit IT 70000'''




'''from collections import namedtuple
Emp = namedtuple("Details",["emp_id","emp_name","department","salary"])
n = int(input("Enter number of Employees: "))

Employees=[]
for i in range(n):
    print(f"Enter Employee{i+1} details: ")
    id=int(input("Enter Employee ID: "))
    name=input("Enter Employee Name: ")
    d=input("Enter Employee Department: ")
    s=float(input("Enter Employee Salary: "))
    Employees.append(Emp(id,name,d,s))

target = input("Enter Department Name: ").lower()

high_salary=Employees[0]
lowest_salary=Employees[0]
for i in range(len(Employees)):
    if Employees[i].salary>high_salary.salary:
        high_salary=Employees[i]
    elif Employees[i].salary<lowest_salary.salary:
        lowest_salary=Employees[i]
all_Sum=0
for i in range(len(Employees)):
    all_Sum+=Employees[i].salary

for i in Employees:
    print(*i)
print("\nHigh Salary Employee: \n",*high_salary)
print("\nLow Salary Employee: \n",*lowest_salary)
print("\nAverage Salary : \n", all_Sum/n)

print()
for i in range(len(Employees)):
    if Employees[i].department.lower()==target:
        print(*Employees[i])'''








'''=====================================================================
QUESTION 2: STUDENT RESULT PROCESSING
=====================================

A training institute wants to manage student records using NamedTuple.

Fields:
roll_no, name, course, marks

Requirements:

1. Read N student records from the user and store them in a list of NamedTuples.

---

2. Display all student details.

---

3. Find and display the topper of the class.

---

4. Count and display the number of students scoring above 80 marks.

---

5. Calculate and display the average marks.

---

6. Accept a course name from the user and display all students enrolled in that course.

---

Test Case:

Input:
Enter number of students: 4

1 Ravi Python 85
2 Anjali Java 78
3 Karan Python 92
4 Pooja Testing 88

Enter course: Python

Expected Output:
Topper:
3 Karan Python 92

Students Above 80:
3

Average Marks:
85.75

Students in Python Course:
1 Ravi Python 85
3 Karan Python 92'''

'''from collections import namedtuple
S = namedtuple("Details",["roll_no","name","course","marks"])
n = int(input("Enter number of Students: "))

Students=[]
for i in range(n):
    print(f"Enter Student{i+1} Details: ")
    r=int(input("Enter Roll No:"))
    name=input("Enter Name: ")
    c=input("Enter Course: ")
    m=int(input("Enter Marks: "))
    Students.append(S(r,name,c,m))

Course = input("Enter Course Name: ")

Topper=Students[0]
Above_80 = 0
marks_sum=0
for i in range(len(Students)):
    if Students[i].marks>Topper.marks:
        Topper=Students[i]
    if Students[i].marks>80:
        Above_80+=1
    marks_sum+=Students[i].marks


print("\nTopper: \n",*Topper)
print(f"\n Students Above 80 : \n {Above_80}")
print(f"\n Average Marks: \n {marks_sum/n}")
print(f"\nStudents in {Course} Course: ")
for i in range(len(Students)):
    if Students[i].course==Course:
        print(*Students[i])'''




'''=====================================================================
QUESTION 3: HOSPITAL PATIENT TRACKER
====================================

A hospital stores patient records for daily monitoring.

Fields:
patient_id, patient_name, age, disease

Requirements:

1. Read N patient records from the user and store them in a list of NamedTuples.

---

2. Display all patient details.

---

3. Display patients whose age is above 60 years.

---

4. Search for a patient using Patient ID.

---

5. Count the number of patients suffering from a particular disease.

---

Test Case:

Input:
Enter number of patients: 4

P101 Rajesh 65 Diabetes
P102 Suman 45 Fever
P103 Mohan 70 Diabetes
P104 Rita 35 Cold

Enter Patient ID: P103
Enter Disease: Diabetes

Expected Output:
Patient Found:
P103 Mohan 70 Diabetes

Patients Above 60:
P101 Rajesh 65 Diabetes
P103 Mohan 70 Diabetes

Patients with Diabetes:
2'''


'''from collections import namedtuple
Patient = namedtuple("Patients",["patient_id","patient_name","age","disease"])
N = int(input("Enter Number of Patients: "))

patient=[]
for i in range(N):
    print(f"Enter patient{i+1} Details: ")
    id = input("Enter Patient ID: ")
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    disease = input("Enter Disease: ")
    patient.append(Patient(id,name,age,disease))


print("\n All Patient Details: ")
for i in range(N):
    print(*patient[i])
print()

p_id = input("\nEnter Patient Id: ")
p_disease = input("Enter Disease: ")


x=-1
print(f"Checking.. if Patient found with {p_id} and {p_disease}: ")
for i in range(len(patient)):
    if patient[i].patient_id==p_id and patient[i].disease==p_disease:
        print("Patient Found: ")
        print("\n",*patient[i])
    else:
        print("Patient not found ")

    
print("\n Patients Above 60: ")
for i in range(len(patient)):
    if patient[i].age>60:
        print("\n",*patient[i])

count=0
print("\n Patients with Diabetes: ")
for i in range(len(patient)):
    if patient[i].disease=="Diabetes":
       count+=1
print("",count)'''



'''
=====================================================================
QUESTION 4: ONLINE SHOPPING ORDERS
==================================

An online shopping company stores customer orders using NamedTuple.

Fields:
order_id, customer_name, product_name, amount

Requirements:

1. Read N order records from the user and store them in a list of NamedTuples.

---

2. Display all order details.

---

3. Find and display the order having the highest amount.

---

4. Calculate and display total sales.

---

5. Count the number of orders whose amount is greater than ₹10,000.

---

Test Case:

Input:
Enter number of orders: 5

O101 Rahul Laptop 55000
O102 Priya Mouse 800
O103 Amit Mobile 25000
O104 Neha Keyboard 1500
O105 Rakesh TV 45000

Expected Output:
Highest Value Order:
O101 Rahul Laptop 55000

Total Sales:
127300

Orders Above ₹10,000:
3'''

'''from collections import namedtuple
O = namedtuple("Orders",["order_id","customer_name","product_name","amount"])

n = int(input("Enter Number of Orders: "))
orders=[]
for i in range(n):
    print(f"\nEnter Order{i+1} details: ")
    id=input("Enter Order ID: ")
    o_name=input("Enter Order name: ")
    p_name=input("Enter product name: ")
    a=float(input("Enter product amount: "))
    orders.append(O(id,o_name,p_name,a))

print("\n All Order Details: ")
for i in range(n):
    print(*orders[i])

highest=orders[0]
for i in range(n):
    if orders[i].amount>highest.amount:
        highest=orders[i]
print("\nHighest Value Order:\n",*highest)

count=0
total=0
for i in range(n):
    total+=orders[i].amount
    if orders[i].amount>10000:
        count+=1
print("\nTotal Sales:\n",total)
print("\nOrders Above ₹10,000:\n",count)'''



'''=====================================================================
QUESTION 5: LIBRARY BOOK RECORDS
================================

A library maintains book information using NamedTuple.

Fields:
book_id, title, author, price

Requirements:

1. Read N book records from the user and store them in a list of NamedTuples.

---

2. Display all book details.

---

3. Find and display the most expensive book.

---

4. Search books by author name.

---

5. Calculate and display the average price of all books.

---

Test Case:

Input:
Enter number of books: 4

B101 Python Basics John 450
B102 Java Programming James 550
B103 Data Science John 700
B104 SQL Guide Smith 300

Enter Author Name: John

Expected Output:
Most Expensive Book:
B103 Data Science John 700

Average Book Price:
500.0

Books Written By John:
B101 Python Basics John 450
B103 Data Science John 700'''

'''from collections import namedtuple

Book = namedtuple("Books", ["book_id", "title", "author", "price"])

n = int(input("Enter number of books: "))
books = []
for i in range(n):
    print(f"\nEnter Book {i+1} details:")
    book_id = input("Enter Book ID: ")
    title = input("Enter Book Title: ")
    author = input("Enter Author Name: ")
    price = int(input("Enter Book Price: "))
    books.append(Book(book_id, title, author, price))

target_author = input("\nEnter Author Name: ")

print("\nMost Expensive Book:")
expensive_book = books[0]
for b in books:
    if b.price > expensive_book.price:
        expensive_book = b
print(*expensive_book)

print("\nAverage Book Price:")
total_price = 0
for b in books:
    total_price += b.price
print(total_price / n)

print(f"\nBooks Written By {target_author}:")
for b in books:
    if b.author.lower() == target_author.lower():
        print(*b)'''





'''6.
NOTE: using tuple only
An electronics store wants to maintain product information. Since product details should not be modified accidentally,
 each product record is stored as a tuple.

Tuple Format:

(product_id, product_name, price)

Requirements:

Read N product details from the user and store them as tuples in a list.
Display all product details.
Find and display the costliest product.
Find and display the cheapest product.
Calculate and display the average price of all products.
Display all products whose price is greater than ₹50,000.

Test Case:

Input:

Enter number of products: 4

P101 Laptop 65000
P102 Mobile 25000
P103 Television 80000
P104 Tablet 30000

Expected Output:

All Products:
('P101', 'Laptop', 65000)
('P102', 'Mobile', 25000)
('P103', 'Television', 80000)
('P104', 'Tablet', 30000)

Costliest Product:
('P103', 'Television', 80000)

Cheapest Product:
('P102', 'Mobile', 25000)

Average Price:
50000.0

Products Above ₹50,000:
('P101', 'Laptop', 65000)
('P103', 'Television', 80000)'''



'''n = int(input("Enter number of products: "))
products = []
for i in range(n):
    print(f"\nEnter Product {i+1} details:")
    product_id = input("Enter Product ID: ")
    product_name = input("Enter Product Name: ")
    price = int(input("Enter Price: "))
    products.append((product_id, product_name, price))

print("\nAll Products:")
for p in products:
    print(p)

costliest = products[0]
cheapest = products[0]
total_price = 0
for p in products:
    if p[2] > costliest[2]:
        costliest = p
    if p[2] < cheapest[2]:
        cheapest = p
    total_price += p[2]

print("\nCostliest Product:")
print(costliest)

print("\nCheapest Product:")
print(cheapest)

print("\nAverage Price:")
print(total_price / n)

print("\nProducts Above ₹50,000:")
for p in products:
    if p[2] > 50000:
        print(p)'''




'''7.
A cricket academy wants to analyze player performance. Each player's information is stored as a tuple.

Tuple Format:

(player_id, player_name, runs_scored)

Requirements:

Read N player records from the user and store them as tuples in a list.
Display all player records.
Find and display the player who scored the highest runs.
Find and display the player who scored the lowest runs.
Calculate and display the total runs scored by all players.
Calculate and display the average runs scored.
Display players who scored more than 50 runs.

Test Case:

Input:

Enter number of players: 5

101 Virat 82
102 Rohit 45
103 Gill 120
104 Hardik 38
105 SKY 76

Expected Output:

All Players:
(101, 'Virat', 82)
(102, 'Rohit', 45)
(103, 'Gill', 120)
(104, 'Hardik', 38)
(105, 'SKY', 76)

Highest Scorer:
(103, 'Gill', 120)

Lowest Scorer:
(104, 'Hardik', 38)

Total Runs:
361

Average Runs:
72.2

Players Scoring More Than 50 Runs:
(101, 'Virat', 82)
(103, 'Gill', 120)
(105, 'SKY', 76)'''


n = int(input("Enter number of players: "))
players = []
for i in range(n):
    print(f"\nEnter Player {i+1} details:")
    player_id = int(input("Enter Player ID: "))
    player_name = input("Enter Player Name: ")
    runs_scored = int(input("Enter Runs Scored: "))
    players.append((player_id, player_name, runs_scored))

print("\nAll Players:")
for p in players:
    print(p)

highest_scorer = players[0]
lowest_scorer = players[0]
total_runs = 0
for p in players:
    if p[2] > highest_scorer[2]:
        highest_scorer = p
    if p[2] < lowest_scorer[2]:
        lowest_scorer = p
    total_runs += p[2]

print("\nHighest Scorer:")
print(highest_scorer)

print("\nLowest Scorer:")
print(lowest_scorer)

print("\nTotal Runs:")
print(total_runs)

print("\nAverage Runs:")
print(total_runs / n)

print("\nPlayers Scoring More Than 50 Runs:")
for p in players:
    if p[2] > 50:
        print(p)

















