'''1.
Employee Record Sorting (Lambda)


A company stores employee details as (Name, Salary). The HR department wants to sort the employees based on salary.

Task

Write a Python program to sort the employee records using a lambda expression.

Input
employees = [("Rahul",45000),("Amit",30000),("Neha",55000),("Priya",40000)]
Output
[('Amit', 30000), ('Priya', 40000), ('Rahul', 45000), ('Neha', 55000)]'''


'''employees = [("Rahul",45000),("Amit",30000),("Neha",55000),("Priya",40000)]
s1=sorted(employees,key=lambda employees:employees[1])
print(s1)'''



'''
2.Employee Bonus Calculation (Using filter() and map() with Lambda Expressions)


A software company wants to reward its high-performing employees with a 10% bonus. However, only employees earning ₹50,000 or more are eligible for
 the bonus.

As a software developer, your task is to:

Filter the salaries of eligible employees.
Calculate the updated salary after adding a 10% bonus.
Display the final salaries of the eligible employees.

Note: Use filter() to identify eligible employees and map() to calculate the updated salaries. Both operations must use lambda expressions.

Input Format
The first line contains an integer N, representing the number of employees.
The second line contains N space-separated salary values.
Output Format

Display the updated salaries of all eligible employees after adding a 10% bonus.

Sample Input
Enter the number of employees:
6

Enter the salaries:
35000 50000 62000 45000 70000 55000
Sample Output
Eligible Employees' Updated Salaries:
55000.0 68200.0 77000.0 60500.0'''


'''l=[]
n=int(input("enter the number of employees: "))


for i in range(n):
    sal=int(input("enter the salaries: "))
    l.append(sal)

print("Eligible Employees' Updated Salaries:")

x=filter(lambda x:x if x>=50000 else False,l)
y=map(lambda y:y+y*0.10,x)
print(list(y))
print(y)'''


'''
3.Online Shopping Discount (Using filter() and map() with Lambda Expressions)

An online shopping website is running a Festive Sale. Customers who purchase products worth ₹2,000 or more are eligible for a 20% discount.

As a software developer, your task is to:

Filter the prices of products that are ₹2,000 or more.
Calculate the discounted price by applying a 20% discount.
Display the final discounted prices.

Note: Use filter() to identify eligible products and map() to calculate the discounted prices. Both operations must use lambda expressions.

Input Format
The first line contains an integer N, representing the number of products.
The second line contains N space-separated product prices.
Output Format

Display the discounted prices of all eligible products.

Sample Input
Enter the number of products:
6

Enter the product prices:
1500 2500 1800 3000 4500 1200
Sample Output
Discounted Prices:
2000.0 2400.0 3600.0'''



'''l=[]
n=int(input("enter the number of products: "))


for i in range(n):
    price=int(input("enter the prices: "))
    l.append(price)

print("Discounted Prices:")

x=filter(lambda x: x>=2000,l)
y=map(lambda y:y-(y*0.20),x)
print(list(y))
print(*y)'''


'''
4.Assignment: Scholarship Eligibility System (Using filter(), map(), and sorted() with Lambda Expressions)

A university is offering scholarships to students based on their academic performance.

The scholarship committee has decided on the following rules:

Only students who score 75 marks or above are eligible for the scholarship.
Eligible students will receive 5 bonus marks to reward their outstanding performance.
Finally, the updated marks should be displayed in descending order.

As a software developer, your task is to automate this process using Python.

Note: Use filter() to select eligible students, map() to add the bonus marks, and sorted() to display the final marks in descending order. All three operations must use lambda expressions.

Task

Write a Python program that:

Filters students who have scored 75 or above.
Adds 5 bonus marks to each eligible student.
Sorts the updated marks in descending order.
Displays the final list of scholarship marks.
Input Format
The first line contains an integer N, representing the number of students.
The second line contains N space-separated marks.
Output Format

Display the updated scholarship marks in descending order.

Sample Input
Enter the number of students:
8

Enter the marks:
65 80 92 74 88 76 55 95
Sample Output
Scholarship Marks:
100 97 93 85 81'''

l=[]
n=int(input("enter the number of students: "))

for i in range(n):
    mark=int(input("enter the marks: "))
    l.append(mark)

print("Scholarship Marks: ")

x=filter(lambda x: x>=75,l)
y=map(lambda y:y+5,x)
z=sorted(y,reverse=True)
print(list(z))
print(*z)
