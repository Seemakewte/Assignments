'''1. Count Pairs with Difference K

A company records the ages of employees. Find how many pairs of employees have an age difference exactly equal to K.

Problem Statement:

Given an array of employee ages and an integer K, count the number of pairs whose absolute difference is K.

Example:

Input:

N = 5
K = 2
ages[] = {1, 5, 3, 4, 2}

Output:

3

Explanation:

(1,3), (3,5), (2,4)'''

'''n = int(input("Enter number of ages: "))
k = int(input("Enter the difference: "))
arr=list(map(int,input("Enter ages :").split(",")))

#counting the pairs with given difference
count=0
for i in range(n):
    for j in range(i+1,n):
        if abs(arr[i]-arr[j])==k:
            count+=1

print(f"Pairs with {k} difference : {count}")'''



'''2.Secure Password Analysis

A cybersecurity team wants to identify pairs of passwords having no common characters.

Problem Statement:

Given N strings, count the number of pairs that do not share any common character.

Example:

Input

N = 4
passwords[] = {"abc", "de", "fg", "ad"}

Output

3

Explanation

("abc","de")
("abc","fg")
("de","fg")'''

'''n = int(input("Enter the size of strings: "))

passwords=list(input("Enter Passwords: ").split(","))

count=0
for i in range(n):
    for j in range(i+1,n):
        flag=True
        for k in passwords[i]:
            if k in passwords[j]:
                flag=False
                break
        if flag:
            count+=1
print(count)'''


'''3.MATRIX PERFORMANCE EVALUATION SYSTEM

A company records the monthly performance scores of employees in a matrix format. Each row represents an employee and each column represents a month.

The HR department wants a menu-driven application to analyze employee performance.

Menu
1. Find Employee with Highest Total Score
2. Find Month with Lowest Average Score
3. Display Employee-wise Maximum Score
4. Exit
Requirements
Choice 1 – Find Employee with Highest Total Score
Calculate the sum of each row.
Display the employee number having the highest total score.
Choice 2 – Find Month with Lowest Average Score
Calculate the average of each column.
Display the month having the lowest average score.
Choice 3 – Display Employee-wise Maximum Score
Find and display the maximum value present in each row.
Sample Input
10 20 30
40 50 60
25 35 45
Output
Employee 2 has Highest Total Score = 150

Month 1 Average = 25
Month 2 Average = 35
Month 3 Average = 45

Employee 1 Max Score = 30
Employee 2 Max Score = 60
Employee 3 Max Score = 45'''

'''n = int(input("Enter number of Employees: "))
matrix=[]
for i in range(n):
    row=[]
    row = list(map(int,input(f"Enter Employee{i+1} per month score: ").split()))
    matrix.append(row)

while True:
    print("""
========= MATRIX PERFORMANCE EVALUATION SYSTEM ==
Menu
1. Find Employee with Highest Total Score
2. Find Month with Lowest Average Score
3. Display Employee-wise Maximum Score
4. Exit""")
    choice = int(input("Enter choice: "))
    match choice:
        case 1:
            highest = sum(matrix[0])
            highest_employee = 1

            for i in range(len(matrix)):
                r_sum = sum(matrix[i])

                if r_sum > highest:
                    highest = r_sum
                    highest_employee = i + 1

            print(f"Employee {highest_employee} has Highest Total Score = {highest}")

        case 2:
            months = len(matrix[0])

            lowest_avg = None
            lowest_month = None

            for j in range(months):
                col_sum = 0

                for i in range(len(matrix)):
                    col_sum += matrix[i][j]

                avg = col_sum / len(matrix)

                print(f"Month {j+1} Average = {avg}")

                if lowest_avg is None or avg < lowest_avg:
                    lowest_avg = avg
                    lowest_month = j + 1

            print(f"\nMonth {lowest_month} has Lowest Average Score = {lowest_avg}")

        case 3:
            print()

            for i in range(len(matrix)):
                print(f"Employee {i+1} Max Score = {max(matrix[i])}")

        case 4:
            print("Exiting Program...")
            break

        case _:
            print("Invalid Choice!")'''

            


'''4.
Find common elements in three sorted arrays.
Given three arrays sorted in increasing order. Find the elements that are common in all three arrays.
Note: can you take care of the duplicates without using any additional Data Structure?
Example 1:
Input:
n1 = 6; A = {1, 5, 10, 20, 40, 80}
n2 = 5; B = {6, 7, 20, 80, 100}
n3 = 8; C = {3, 4, 15, 20, 30, 70, 80, 120}
Output: 20 80
Explanation: 20 and 80 are the only
common elements in A, B and C.'''

'''a = list(map(int, input("Enter first array: ").split()))
b = list(map(int, input("Enter second array: ").split()))
c = list(map(int, input("Enter third array: ").split()))

ans = []

for x in a:
    if x in b and x in c and x not in ans:
        ans.append(x)

print("Common elements:", ans)'''


'''5.
Rearrange the array in alternating positive and negative items
Given an unsorted array Arr of N positive and negative numbers. 
Your task is to create an array of alternate positive and negative numbers 
without changing the relative order of positive and negative numbers.
Note: Array should start with positive number.

Example 1:
Input: 
N = 9
Arr[] = {9, 4, -2, -1, 5, 0, -5, -3, 2}
Output:
9 -2 4 -1 5 -5 0 -3 2
Example 2:
Input: 
N = 10
Arr[] = {-5, -2, 5, 2, 4, 7, 1, 8, 0, -8}
Output:
5 -5 2 -2 4 -8 7 1 8 0'''




arr = list(map(int, input("Enter elements: ").split()))

p = []
n = []

for i in arr:
    if i < 0:
        n.append(i)
    else:
        p.append(i)

final = []

for p1, n1 in zip(p, n):
    final.append(p1)
    final.append(n1)

if len(p) > len(n):
    final.extend(p[len(n):])
else:
    final.extend(n[len(p):])

print(final)




























