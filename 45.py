'''
Employee Data Processing System

A company stores information about its employees in two forms:

A list of employee ages.
A string containing employee names separated by spaces.

The HR department wants a Python application that can perform different operations on this data through a menu-driven system. To make the application modular and easy to maintain, each operation must be implemented using a separate function that accepts data as a parameter and returns the result.

Problem Statement

Develop a menu-driven Python application called Employee Data Processing System.

The program should allow the HR department to perform the following operations:

Functions on Employee Ages (List)
1. find_second_highest_age(age_list)
Accept a list of employee ages.
Return the second highest age.
2. count_senior_employees(age_list)
Accept a list of employee ages.
Consider employees aged 50 years or above as senior employees.
Return the count of senior employees.
3. remove_duplicate_ages(age_list)
Accept a list of employee ages.
Return a new list after removing duplicate ages while maintaining the original order.
Functions on Employee Names (String)
4. count_names_starting_with_vowel(names)
Accept a string containing employee names separated by spaces.
Return the number of names that start with a vowel (A, E, I, O, U).
5. longest_name(names)
Accept a string containing employee names separated by spaces.
Return the employee name having the maximum number of characters.
Menu
========== EMPLOYEE DATA PROCESSING SYSTEM ==========
1. Find Second Highest Employee Age
2. Count Senior Employees
3. Remove Duplicate Ages
4. Count Names Starting with a Vowel
5. Find Longest Employee Name
6. Exit
====================================================
Enter your choice:
Sample Input
Employee Ages:
34 55 29 60 55 42 60 51

Employee Names:
Ajay Rahul Esha Omkar Ishita Neha
Sample Output
Second Highest Age : 55
Senior Employees : 4
Unique Ages : [34, 55, 29, 60, 42, 51]
Names Starting with Vowel : 3
Longest Employee Name : Ishita
Instructions
Implement all operations using separate functions.
Each function must accept parameters and return the result.
Do not print results inside the functions.
The menu should continue to appear until the user selects Exit.
Display an appropriate message for an invalid choice.
Use meaningful function and variable names and follow proper indentation'''

'''def sec_high(a):
    l=sorted(list(set(a)))
    return l[-2]

def senior(a):
    x=filter(lambda x:x if x>=50 else False,a)
    return x
    
def remove_dupi(a):
    res=[]
    for i in a:
        if i not in res:
           res.append(i)
    return res

def vowel(n):
    v="aeiouAEIOU"
    count=0
    for i in n:
      if i[0] in v:
          count+=1
    return count

def longest_name(n):
    from functools import reduce
    x=reduce(lambda x,y:x if len(x)>len(y) else y,n)
    return x

age=[34,55,29,60,55,42,60,51]

name=["Ajay","Rahul","Esha","Omkar","Ishita","Neha"]

while True:
    print("""========== EMPLOYEE DATA PROCESSING SYSTEM ==========
1. Find Second Highest Employee Age
2. Count Senior Employees
3. Remove Duplicate Ages
4. Count Names Starting with a Vowel
5. Find Longest Employee Name
6. Exit
====================================================
""")

    ch=int(input("Enter your choice:"))

    match ch:
        case 1:
            a=sec_high(age)
            print("Second Highest Age:",a)
 
        case 2:
            b=list(senior(age))
            print("Senior Employees : ",len(b))

        case 3:
            c=remove_dupi(age)
            print("Unique Ages : ",c)

        case 4:
            d=vowel(name)
            print("Names Starting with Vowel :",d)
  
        case 5:
            e=longest_name(name)
            print("Longest Employee Name :",e)

        case 6:
            break

        case _:
            print("Invalid Input")'''
















