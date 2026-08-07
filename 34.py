'''1 june 2026 matrix Assigmnents'''

'''1.Second Largest Unique Number
Scenario

A sports academy stores athlete scores in a list.

Find the second largest unique score.

Requirements
Read N and list elements from user
Find second largest unique number
If not available, display a message
Test Case

Input:

[10, 20, 30, 40, 40]

Output:

Second Largest = 30'''

'''n = int(input("Enter number of elements: "))

lst = []
for i in range(n):
    lst.append(int(input()))

largest = lst[0]
second = None

for i in range(1, n):
    if lst[i] > largest:
        second = largest
        largest = lst[i]
    elif lst[i] != largest:
        if second is None or lst[i] > second:
            second = lst[i]

if second is None:
    print("Second Largest Unique Number not available")
else:
    print("Second Largest =", second)''' 





'''2.Student Pass List Generator (Using List Comprehension)

A school stores student marks in a list. Generate a new list containing only the marks of students who have passed (marks ≥ 40).

Requirements
Read N and marks from user
Use List Comprehension
Create Pass List
Display Pass Count
Test Case

Input:

[25, 40, 55, 78, 30, 90]

Output:

Pass List = [40, 55, 78, 90]
Pass Count = 4'''

'''n = int(input("Enter number of students: "))

marks = []
for i in range(n):
    marks.append(int(input()))

pass_list = [mark for mark in marks if mark >= 40]

print("Pass List =", pass_list)
print("Pass Count =", len(pass_list))'''

'''3.A company stores employee salaries in a list. Employees earning less than ₹30,000 receive a ₹5,000 bonus.

Requirements
Read N and salaries from user
Use List Comprehension
Create Updated Salary List after bonus
Display updated salaries
Test Case

Input:

[25000, 35000, 28000, 50000]

Output:

Updated Salary List = [30000, 35000, 33000, 50000]'''

'''n = int(input("Enter number of employees: "))

salary = []
for i in range(n):
    salary.append(int(input()))

updated_salary = [s + 5000 if s < 30000 else s for s in salary]

print("Updated Salary List =", updated_salary)'''



'''4.====================================================================
 Warehouse Inventory Multiplication Analyzer   *****MATRIX****
====================================================================


A warehouse stores product quantities in different sections and racks.
The inventory data is maintained in the form of a matrix.

Rows represent warehouse sections.
Columns represent racks.
Each cell contains the quantity of products stored.

The warehouse manager wants to display the inventory matrix and find
the multiplication of all quantities stored in the warehouse.

Requirements

* Read number of rows from user
* Read number of columns from user
* Read all matrix elements from user
* Display the complete matrix
* Find multiplication of all elements
* Display the final product

Test Case 1

Input:

Rows = 2
Columns = 3

Matrix:

1 2 3
4 5 6

Output:

Matrix:

1 2 3
4 5 6

Multiplication of All Elements = 720

------------------------------------------------------------

Test Case 2

Input:

Rows = 3
Columns = 2

Matrix:

2 3
4 5
1 2

Output:

Matrix:

2 3
4 5
1 2

Multiplication of All Elements = 240

------------------------------------------------------------

Test Case 3

Input:

Rows = 2
Columns = 2

Matrix:

10 2
3 1

Output:

Matrix:

10 2
3 1

Multiplication of All Elements = 60

------------------------------------------------------------

Test Case 4

Input:

Rows = 2
Columns = 2

Matrix:

0 2
3 4

Output:

Matrix:

0 2
3 4

Multiplication of All Elements = 0

------------------------------------------------------------

Additional Requirements

Also display:

Total Number of Elements
Largest Element
Smallest Element
Multiplication of All Elements

Sample Output

===== MATRIX REPORT =====

Matrix:

1 2 3
4 5 6

Total Elements            : 6
Largest Element           : 6
Smallest Element          : 1
Multiplication of Elements: 720'''


'''rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

matrix = []

print("Enter matrix elements:")

for i in range(rows):
    row = []
    for j in range(cols):
        row.append(int(input(f"Element [{i}][{j}]: ")))
    matrix.append(row)

product = 1
largest = matrix[0][0]
smallest = matrix[0][0]
total_elements = rows * cols

for row in matrix:
    for num in row:
        product *= num

        if num > largest:
            largest = num

        if num < smallest:
            smallest = num

print("\n===== MATRIX REPORT =====\n")

print("Matrix:")
for row in matrix:
    for num in row:
        print(num, end=" ")
    print()

print("\nTotal Elements            :", total_elements)
print("Largest Element           :", largest)
print("Smallest Element          :", smallest)
print("Multiplication of Elements:", product)'''




'''5.

====================================================================
 Student Classroom Matrix Analysis
====================================================================

Scenario

A school stores student marks in a matrix.

Rows represent different classrooms.
Columns represent students in each classroom.

The principal wants to analyze the performance of each classroom by
calculating the total marks scored by students in every row.

Requirements

* Read number of rows from user
* Read number of columns from user
* Read all matrix elements from user
* Display the complete matrix
* Find Row Wise Sum
* Display sum of each row separately

Test Case 1

Input:

Rows = 3
Columns = 3

Matrix:

10 20 30
40 50 60
70 80 90

Output:

Matrix:

10 20 30
40 50 60
70 80 90

Row 1 Sum = 60
Row 2 Sum = 150
Row 3 Sum = 240

------------------------------------------------------------

Test Case 2

Input:

Rows = 2
Columns = 4

Matrix:

1 2 3 4
5 6 7 8

Output:

Matrix:

1 2 3 4
5 6 7 8

Row 1 Sum = 10
Row 2 Sum = 26

------------------------------------------------------------

Test Case 3

Input:

Rows = 2
Columns = 2

Matrix:

100 200
300 400

Output:

Matrix:

100 200
300 400

Row 1 Sum = 300
Row 2 Sum = 700

------------------------------------------------------------

Additional Challenge

Also Display:

* Row Wise Sum
* Row Wise Average
* Row Having Maximum Sum
* Grand Total of Matrix

Sample Output

===== MATRIX REPORT =====

Matrix:

10 20 30
40 50 60
70 80 90

Row 1 Sum = 60
Row 2 Sum = 150
Row 3 Sum = 240

Row 1 Average = 20.0
Row 2 Average = 50.0
Row 3 Average = 80.0

Maximum Sum Row = Row 3
Grand Total = 450

===================================================================='''




'''rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

matrix = []

print("Enter matrix elements:")

for i in range(rows):
    row=[]
    for j in range(cols):
        row.append(int(input(f"{i+1} Row {j+1} Element: ")))
    matrix.append(row)


print("""
===== MATRIX REPORT =====

Matrix:
""")
row_sum=[]
total=0
for i in matrix:
    sum=0
    for j in i:
        sum+=j
        print(j,end=" ")
    row_sum.append(sum)
    total+=sum
    print()
print()

max_sum = row_sum[0]
max_row = 0

for i in range(len(row_sum)):
    print(f"Row {i+1} Sum = {row_sum[i]}")

    if row_sum[i] > max_sum:
        max_sum = row_sum[i]
        max_row = i
print()
for i in range(len(row_sum)):
    print(f"Row {i+1} Average = {row_sum[i]/cols}")
print()
print(f"Row with maximum Sum {max_row+1}")
print(f"Grand Total = {total}")'''




























