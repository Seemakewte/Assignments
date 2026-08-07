'''1.
STUDENT RESULT MANAGEMENT SYSTEM

Scenario:

A college examination department wants to automate the process of generating student results. The staff should be able to enter student details, calculate marks, determine grades, and display a complete report card using a menu-driven application.

Develop a Python program using multiple user-defined functions and a menu-driven approach to perform the following operations.

MENU

1. Add Student Details
2. Calculate Total Marks
3. Calculate Percentage
4. Find Grade
5. Display Complete Result
6. Find Highest Subject Mark
7. Find Lowest Subject Mark
8. Exit

Functional Requirements

1. Add Student Details

   * Student Name
   * Roll Number
   * Marks of 5 Subjects

2. Calculate Total Marks

3. Calculate Percentage

4. Find Grade

5. Display Complete Result

6. Find Highest Subject Mark

7. Find Lowest Subject Mark

8. Exit

Grade Criteria

Percentage        Grade

90 - 100          A+
80 - 89           A
70 - 79           B
60 - 69           C
50 - 59           D
Below 50          Fail

Constraints

* Marks should be between 0 and 100.
* Display an appropriate message for invalid marks.
* The program should continue until the user chooses Exit.

Sample Input / Output

******** STUDENT RESULT MANAGEMENT ********

1. Add Student Details
2. Calculate Total Marks
3. Calculate Percentage
4. Find Grade
5. Display Result
6. Find Highest Mark
7. Find Lowest Mark
8. Exit

Enter Choice : 1

Enter Student Name : Ajay
Enter Roll Number : 101

Enter Mark 1 : 78
Enter Mark 2 : 85
Enter Mark 3 : 92
Enter Mark 4 : 88
Enter Mark 5 : 77

Student details added successfully.

Enter Choice : 2

Total Marks = 420

Enter Choice : 3

Percentage = 84.0

Enter Choice : 4

Grade = A

Enter Choice : 6

Highest Mark = 92

Enter Choice : 7

Lowest Mark = 77

Enter Choice : 5

----------- RESULT CARD -----------

Name        : Ajay
Roll Number : 101

Marks
Subject 1 : 78
Subject 2 : 85
Subject 3 : 92
Subject 4 : 88
Subject 5 : 77

Total Marks : 420
Percentage  : 84.0
Grade       : A
Highest Mark: 92
Lowest Mark : 77

Enter Choice : 8

Thank You. Program Terminated.

Important Instructions

1. The solution must be developed using multiple user-defined functions.
2. Use appropriate parameters wherever data needs to be passed between functions.
3. Use return statements wherever a function needs to send a result back to the caller.
4. Avoid using unnecessary global variables.
5. Implement the application using a menu-driven approach.
6. Perform proper input validation.
7. Write meaningful function names and maintain proper code readability.
'''


'''marks=[]

def total(l):
    return sum(l)

def percentage(l):
    return sum(l)/5

def grade(l):
    x=percentage(l)
    if x>=90:
        return "A+"
    elif x>=80:
        return "A"
    elif x>=70:
        return "B"
    elif x>=60:
        return "C"
    elif x>=50:
        return "D"
    else:
        return "Fail"
    
def highest(l):
    return max(l)

def lowest(l):
    return min(l)  

print("""\nMENU
1. Add Student Details
2. Calculate Total Marks
3. Calculate Percentage
4. Find Grade
5. Display Complete Result
6. Find Highest Subject Mark
7. Find Lowest Subject Mark
8. Exit""")
while True:

    choice=int(input("\nEnter choice: "))
    match choice:
        case 1:
            name=input("\nEnter Student Name : ")
            rollno=int(input("Enter Roll Number : "))
            print()
            for i in range(5):
                marks.append(int(input(f"Enter Mark {i+1} : ")))
            print("\nStudent details added successfully.")
            #print(marks)
        
        case 2:
            print("\nTotal Marks = ",total(marks))

        case 3:
            print("\nPercentage =",percentage(marks))    

        case 4:
            print("\nGrade = ",grade(marks))

        case 5:
            print("\n----------- RESULT CARD -----------\n")   
            print("Name".ljust(12," "),":",name)
            print("Roll Number".ljust(12," "),":",rollno ) 

            print("\nMarks")
            for i in range(len(marks)):
                print(f"Subject {i+1} :",marks[i])

            print("\nTotal Marks :",total(marks))    
            print("Percentage  :",percentage(marks))
            print("Grade       :",grade(marks))
            print("Highest Mark:",highest(marks))
            print("Lowest Mark :",lowest(marks))

        case 6:
            print("\nHighest Mark =",highest(marks))

        case 7:
            print("\nLowest Mark =",lowest(marks))        

        case 8:
            print("\nThank You. Program Terminated.")
            break

        case _:
            print("\nInvalid choice: ") '''








'''2.
NUMBER ANALYSIS SYSTEM

Scenario:

A software company wants to develop a Number Analysis System. The application should be menu-driven and perform different mathematical operations on a given number.

MENU

1. Check Perfect Number
2. Check Prime Number
3. Find Reverse of a Number
4. Calculate Factorial
5. Display Factors of a Number
6. Exit

Requirements

Choice 1 – Check Perfect Number

* Accept a number from the user.
* Pass the number to a function.
* The function should return True if the number is Perfect, otherwise False.
* Display an appropriate message based on the returned value.

Choice 2 – Check Prime Number

* Accept a number from the user.
* Pass the number to a function.
* The function should return a message such as "Prime Number" or "Not a Prime Number".
* Display the returned message.

Choice 3 – Find Reverse of a Number

* Accept a number from the user.
* Pass the number to a function.
* The function should return the reversed number.
* Display the returned value.

Choice 4 – Calculate Factorial

* Accept a number from the user.
* Pass the number to a function.
* The function should return the factorial value.
* Display the returned value.

Choice 5 – Display Factors of a Number

* Accept a number from the user.
* Pass the number to a function.
* The function should return all factors of the given number.
* Display the returned factors.

Choice 6 – Exit

Sample Output

Enter Choice : 1

Enter Number : 28

28 is a Perfect Number

---

Enter Choice : 2

Enter Number : 17

Prime Number

---

Enter Choice : 3

Enter Number : 1234

Reverse Number : 4321

---

Enter Choice : 4

Enter Number : 5

Factorial : 120

---

Enter Choice : 5

Enter Number : 12

Factors : 1 2 3 4 6 12

---

Important Instructions

1. Create separate functions for each operation.
2. Use parameters to pass values to functions.
3. Use return statements appropriately.
4. Different functions should return different types of values such as Boolean, String, Integer, and Collection/List.
5. Avoid using global variables.
6. Implement the solution using a menu-driven approach.
7. Write meaningful function names and maintain proper code readability.
'''

'''def perfect(num):
    sum=0
    for i in range(1,num//2+1):
        if num%i==0:
            sum=sum+i
    if sum==num:
        return True
    else:
        return False
    
def prime(num):    
    if num<2:
        return "Not a Prime Number"
    else:
        for i in range(2,num//2+1):
            if num%i==0:
                return "Not a Prime Number"
        else:
            return "Prime Number"
        
    
def reverse(num):
    num=str(num)
    rev=num[::-1]
    rev=int(rev)
    return rev    

def factorial(num):
    res=1
    for i in range(1,num+1):
        res=res*i
    return res   

def factors(num):
    res=[]
    for i in range(1,num+1):
        if num%i==0:
            res.append(i)
    return res    


    
print("""\nMENU
1. Check Perfect Number
2. Check Prime Number
3. Find Reverse of a Number
4. Calculate Factorial
5. Display Factors of a Number
6. Exit""")
while True:
    choice=int(input("\nEnter choice: "))
    match choice:
        case 1:
            n=int(input("\nEnter Number : "))
            print()
            if perfect(n)==True:
                print(n,"is a Perfect Number")
            else:
                print(n,"is NOT a Perfect Number")    

        case 2:
            n=int(input("\nEnter Number : "))
            print()
            print(prime(n))
         
        case 3:
            n=int(input("\nEnter Number : "))
            print()
            print("Reverse Number :",reverse(n))

        case 4:
            n=int(input("\nEnter Number : "))
            print()    
            print("Factorial :",factorial(n))

        case 5:
            n=int(input("\nEnter Number : "))
            print()
            print("Factors : ",end="")
            for i in factors(n):
                print(i,end=" ")
            print()

        case 6:
            print("\nThank you...")
            break     

        case _:
            print("\nInvalid choice: ")'''







'''3.
ONLINE SHOPPING SYSTEM

Scenario:

An e-commerce company wants to develop an Online Shopping System. The application should be menu-driven and should demonstrate different types of arguments used in Python functions.

MENU

1. Customer Registration
2. Product Information
3. Generate Invoice
4. Add Multiple Products
5. Display Customer Profile
6. Exit

Requirements

Choice 1 – Customer Registration

* Accept Customer Name, Email, and Mobile Number.
* Pass the values to a function using Positional Arguments.
* Display the registered customer details.

Choice 2 – Product Information

* Accept Product Name, Price, and Category.
* Call the function using Keyword Arguments.
* Display the product details.

Choice 3 – Generate Invoice

* Accept Product Name and Price.
* Tax Percentage should have a default value.
* Use Default Arguments while generating the invoice.
* Display the final amount.

Choice 4 – Add Multiple Products

* Allow the user to enter any number of product prices.
* Pass all prices to a function using Variable Length Arguments (*args).
* Calculate and display the total bill amount.

Choice 5 – Display Customer Profile

* Accept any number of customer details such as Name, City, Email, Mobile, Membership Type, etc.
* Pass the details using Arbitrary Keyword Arguments (**kwargs).
* Display all customer information.

Choice 6 – Exit

Sample Execution

Enter Choice : 1

Enter Name : Ajay
Enter Email : [ajay@gmail.com](mailto:ajay@gmail.com)
Enter Mobile : 9876543210

Customer Registered Successfully

---

Enter Choice : 2

Enter Product Name : Laptop
Enter Price : 55000
Enter Category : Electronics

Product Details Displayed Successfully

---

Enter Choice : 3

Enter Product Name : Laptop
Enter Price : 55000

Invoice Generated Successfully

---

Enter Choice : 4

Enter Number of Products : 4

Enter Price 1 : 100
Enter Price 2 : 200
Enter Price 3 : 300
Enter Price 4 : 400

Total Bill Amount : 1000

---

Enter Choice : 5

Customer Profile Displayed Successfully

---

Enter Choice : 6

Thank You. Program Terminated.

Important Instructions

1. Choice 1 must use Positional Arguments.
2. Choice 2 must use Keyword Arguments.
3. Choice 3 must use Default Arguments.
4. Choice 4 must use Variable Length Arguments (*args).
5. Choice 5 must use Arbitrary Keyword Arguments (**kwargs).
6. Use separate functions for each menu option.
7. Implement the solution using a menu-driven approach.
8. Maintain proper code readability and formatting.

Note:
Marks will be awarded based on the correct usage of the specified argument type in each menu option.
'''


def customer(namee,emaill,mobilee):
    print("Name =",namee)
    print("Email =",emaill)
    print("Mobile =",mobilee)

def product(name,price,category):
    print("Product Name :",name)
    print("Price :",price)
    print("Category :",category)

def invoice(name,price,tax=18):
    print("\nProduct Name :",name)
    print("Price :",price)
    print("Tax : ",tax)
    amount=price + (price*tax/100)
    print("Final Amount :",amount)

def n_products(*l):
    print("\nTotal Bill Amount :",sum(l))   


def profile(**kwargs):
    print()
    for  k,v in kwargs.items():
        print(k,":",v)
    

print("""\nMENU
1. Customer Registration
2. Product Information
3. Generate Invoice
4. Add Multiple Products
5. Display Customer Profile
6. Exit""")
while True:
    choice=int(input("\nEnter choice: "))
    match choice:
        case 1:
            name=input("\nEnter Name : ")
            email=input("Enter Email : ")
            mobile=input("Enter Mobile : ")
            print("\nCustomer Registered Successfully")      
            print("\ncustomer details are:")
            customer(name,email,mobile)

        case 2:
            p_name=input("\nEnter Product Name : ")
            p_price=int(input("Enter Price : "))
            p_categ=input("Enter Category : ")
            print("\nProduct Details are: ")
            product(name=p_name, price=p_price, category=p_categ)

        case 3:    
            p_namee=input("\nEnter Product Name : ")
            p_pricee=int(input("Enter Price : "))
            invoice(p_namee, p_pricee)

        case 4:
            n=int(input("\nEnter Number of Products : "))
            p=[]
            for i in range(n):
                p.append(int(input(f"Enter Price {i+1} : ")))  
           
            n_products(*p)

        case 5:
            namee=input("\nEnter name : ")
            cityy=input("Enter city : ")
            maill=input("Enter Email : ")
            mobilee=int(input("Enter mobile : "))
            typee=input("Enter Membership Type : ")
            profile(Name=namee, City=cityy, Mail=maill, Mobile=mobilee, Membership=typee)

        case 6:
            print("\nThank You. Program Terminated.")
            break

        case _:
            print("\nInvalid choice: ")        


























       