'''Question 1: Employee Salary Management System
Scenario

A company wants to automate employee salary calculations. The HR department needs a system that calculates the gross salary of an employee by including allowances.

Requirements

Create a class named Employee with the following attributes:

employee_id
employee_name
basic_salary

Initialize the values using a constructor.

Calculations
HRA = 20% of Basic Salary
DA = 15% of Basic Salary
Gross Salary = Basic Salary + HRA + DA
Sample Input
Enter Employee ID : E101
Enter Employee Name : Rahul Sharma
Enter Basic Salary : 50000
Sample Output
------ Employee Salary Details ------
Employee ID      : E101
Employee Name    : Rahul Sharma
Basic Salary     : 50000.0
HRA              : 10000.0
DA               : 7500.0
Gross Salary     : 67500.0
'''

'''
class Employee:
    def __init__(self, employee_id, employee_name, basic_salary):
        self.employee_id = employee_id
        self.employee_name = employee_name
        self.basic_salary = basic_salary

    def calculate_salary(self):
        hra = 0.2 * self.basic_salary
        da = 0.15 * self.basic_salary
        gross_salary = self.basic_salary + hra + da
        
        
        print("------ Employee Salary Details------")
        print("Employee ID     :", self.employee_id)
        print("Employee Name   :", self.employee_name)
        print("Basic Salary    :", self.basic_salary)
        print("HRA             :", hra)
        print("DA              :", da)
        print("Gross Salary    :", gross_salary)
        
        
employee_id = input("Enter Employee ID : ")
employee_name = input("Enter Employee Name : ")
basic_salary = float(input("Enter Basic Salary : "))

emp = Employee(employee_id, employee_name, basic_salary)

emp.calculate_salary()'''



'''Question 2: Electricity Bill Calculator
Scenario
An electricity company wants to generate monthly bills for its customers.

Requirements

Create a class named Customer with:

customer_id
customer_name
units_consumed

Initialize the values using a constructor.

Calculations
Cost per Unit = ₹8
Fixed Charge = ₹150
Total Bill = (Units × 8) + 150
Sample Input
Enter Customer ID : C101
Enter Customer Name : Amit Verma
Enter Units Consumed : 350
Sample Output
------ Electricity Bill ------
Customer ID       : C101
Customer Name     : Amit Verma
Units Consumed    : 350
Total Bill Amount : ₹2950.0
'''
'''
class Customer:
    def __init__(self, customer_id, customer_name, units_consumed):
        self.customer_id = customer_id
        self.customer_name = customer_name
        self.units_consumed = units_consumed
        
    def calculate_bill(self):
        cost_per_unit = 8
        fixed_charge = 150
        total_bill = (self.units_consumed * cost_per_unit) + fixed_charge
        return total_bill
    
    def display_bill(self):
        print("\n------ Electricity Bill ------")
        print("Customer ID       :", self.customer_id)
        print("Customer Name     :", self.customer_name)
        print("Units Consumed    :", self.units_consumed)
        print("Total Bill Amount : ₹", self.calculate_bill())
        
        
customer_id = input("Enter Customer ID : ")
customer_name = input("Enter Customer Name : ")
units_consumed = float(input("Enter Units Consumed : "))

customer = Customer(customer_id, customer_name, units_consumed)
customer.display_bill()'''


'''Question 3: Online Shopping System
Scenario

An e-commerce company wants to calculate the final amount payable by customers after applying discounts.

Requirements

Create a class named Product with:

product_id
product_name
quantity
price_per_item

Initialize the values using a constructor.

Calculations
Total Amount = Quantity × Price Per Item
If Total Amount > ₹5000, Discount = 10%
Otherwise, Discount = 5%
Final Amount = Total Amount − Discount
Sample Input
Enter Product ID : P101
Enter Product Name : Laptop
Enter Quantity : 2
Enter Price Per Item : 35000
Sample Output
------ Shopping Bill ------
Product ID        : P101
Product Name      : Laptop
Quantity          : 2
Price Per Item    : 35000.0
Total Amount      : ₹70000.0
Discount          : ₹7000.0
Final Amount      : ₹63000.0
'''

'''
class Product:
    def __init__(self, product_id, product_name, quantity, price_per_item):
        self.product_id = product_id
        self.product_name = product_name
        self.quantity = quantity
        self.price_per_item = price_per_item
   
    def calculate_bill(self):
        total_amount =  self.quantity * self.price_per_item
        
        if total_amount >  5000:
            discount = 0.1 * total_amount
        else:
            discount = 0.05 * total_amount
        
        final_amount = total_amount - discount
        return total_amount, discount, final_amount
    
    
    def display_bill(self):
        total_amount, discount, final_amount = self.calculate_bill()


        print("\n------ Shopping Bill ------")
        print("Product ID        :", self.product_id)
        print("Product Name      :", self.product_name)
        print("Quantity          :", self.quantity)
        print("Price Per Item    :", self.price_per_item)
        print("Total Amount      : ₹", total_amount)
        print("Discount          : ₹", discount)
        print("Final Amount      : ₹", final_amount)


product_id = input("Enter Product ID : ")
product_name = input("Enter Product Name : ")
quantity = int(input("Enter Quantity : "))
price_per_item = float(input("Enter Price Per Item : "))

product = Product(product_id, product_name, quantity, price_per_item)

product.display_bill()'''


'''Question 4: Student Result Processing System
Scenario

A college wants to automate result generation by calculating total marks, percentage, and grade.

Requirements

Create a class named Student with:

roll_number
student_name
marks1
marks2
marks3

Initialize the values using a constructor.

Calculations
Total = Marks1 + Marks2 + Marks3
Percentage = Total / 3
Grade Criteria
Percentage	Grade
90 and above	A
75 to 89	B
60 to 74	C
Below 60	D
Sample Input
Enter Roll Number : 101
Enter Student Name : Priya Sharma
Enter Marks in Subject 1 : 85
Enter Marks in Subject 2 : 90
Enter Marks in Subject 3 : 88
Sample Output
------ Student Result ------
Roll Number      : 101
Student Name     : Priya Sharma
Total Marks      : 263
Percentage       : 87.67
Grade            : B
'''



'''
class Student:
    def __init__(self, roll_number, student_name, marks1, marks2, marks3):
        self.roll_number = roll_number
        self.student_name = student_name
        self.marks1 = marks1
        self.marks2 = marks2
        self.marks3 = marks3
 

    def calculate_result(self):
        total = self.marks1 + self.marks2 + self.marks3
        percentage = total / 3

        if percentage >=90:
            grade = "A"

        elif percentage >=75:
            grade = "B"
              
        elif percentage >=60:
            grade = "C"
        
        else:
            grade ="D"

        return total, percentage, grade

    def display_result(self):
        total, percentage, grade = self.calculate_result()

        print("\n------ Student Result ------")
        print("Roll Number      :", self.roll_number)
        print("Student Name     :", self.student_name)
        print("Total Marks      :", total)
        print("Percentage       :", round(percentage, 2))
        print("Grade            :", grade)



roll_number = input("Enter Roll Number : ")
student_name = input("Enter Student Name : ")
marks1 = int(input("Enter Marks in Subject 1 : "))
marks2 = int(input("Enter Marks in Subject 2 : "))
marks3 = int(input("Enter Marks in Subject 3 : "))

student = Student(roll_number, student_name, marks1, marks2, marks3)

student.display_result()'''


'''Question 5: Hotel Room Booking System
Scenario

A hotel wants to generate the final bill of guests based on the duration of their stay.

Requirements

Create a class named Guest with:

guest_id
guest_name
number_of_days
room_charge_per_day

Initialize the values using a constructor.

Calculations
Room Bill = Number of Days × Room Charge Per Day
GST = 12% of Room Bill
Final Bill = Room Bill + GST
Sample Input
Enter Guest ID : G101
Enter Guest Name : Rohan Mehta
Enter Number of Days : 4
Enter Room Charge Per Day : 2500
Sample Output
------ Hotel Bill ------
Guest ID              : G101
Guest Name            : Rohan Mehta
Number of Days        : 4
Room Charge Per Day   : ₹2500.0
Room Bill             : ₹10000.0
GST (12%)             : ₹1200.0
Final Bill            : ₹11200.0
'''



'''
class Guest:
    def __init__(self, guest_id, guest_name, number_of_days, room_charge_per_day):
        self.guest_id = guest_id
        self.guest_name = guest_name
        self.number_of_days = number_of_days
        self.room_charge_per_day = room_charge_per_day

    def calculate_bill(self):
        room_bill = self.number_of_days * self.room_charge_per_day
        gst = 0.12 * room_bill
        final_bill = room_bill + gst
        return room_bill, gst, final_bill

    def display_bill(self):
        room_bill, gst, final_bill = self.calculate_bill()

        print("\n------ Hotel Bill ------")
        print("Guest ID              :", self.guest_id)
        print("Guest Name            :", self.guest_name)
        print("Number of Days        :", self.number_of_days)
        print("Room Charge Per Day   : ₹", self.room_charge_per_day)
        print("Room Bill             : ₹", room_bill)
        print("GST (12%)             : ₹", gst)
        print("Final Bill            : ₹", final_bill)


guest_id = input("Enter Guest ID : ")
guest_name = input("Enter Guest Name : ")
number_of_days = int(input("Enter Number of Days : "))
room_charge_per_day = float(input("Enter Room Charge Per Day : "))

guest = Guest(guest_id, guest_name, number_of_days, room_charge_per_day)
guest.display_bill()'''




'''Question 6: Library Book Management System


A library wants to maintain information about books. The librarian should be able to:

View book details.
Issue the book to a student.
Return the book.
Requirements

Create a class named Book with the following attributes:

book_id
title
author
status (Initially "Available")

Initialize the values using a constructor.

Create the following methods:
display_details() → Displays all book information.
issue_book() → Changes the status to "Issued".
return_book() → Changes the status to "Available".
Sample Input
Enter Book ID : B101
Enter Book Title : Python Programming
Enter Author Name : John Smith
Sample Output
------ Book Details ------
Book ID     : B101
Title       : Python Programming
Author      : John Smith
Status      : Available

Book issued successfully.

------ Book Details ------
Book ID     : B101
Title       : Python Programming
Author      : John Smith
Status      : Issued

Book returned successfully.

------ Book Details ------
Book ID     : B101
Title       : Python Programming
Author      : John Smith
Status      : Available'''



class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.status = "Available"
        
        
    def display_details(self):
        print("\n------ Book Details ------")
        print("Book ID     :", self.book_id)
        print("Title       :", self.title)
        print("Author      :", self.author)
        print("Status      :", self.status)
        
    def issue_book(self):
        if self.status == "Available":
            self.status = "Issued"
            print("\nBook issued successfully.")
        else:
            print("\nBook is already issued.")
            
    def return_book(self):
        if self.status == "Issued":
            self.status = "Available"
            print("\nBook returned successfully.")
        else:
            print("\nBook is already available.")
            
   
book_id = input("Enter Book ID : ")
title = input("Enter Book Title : ")
author = input("Enter Author Name : ")

book = Book(book_id, title, author)

book.display_details()

book.issue_book()
book.display_details()

book.return_book()
book.display_details()    
    
    