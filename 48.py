'''ASSIGNMENT 1: Hospital Management System (Single Inheritance)
Scenario
A software company has been hired to develop a Hospital Management System. Every person associated with the hospital has some common details, but each category has its own unique information.
Create a base class Person containing:
Person ID
Name
Age
Mobile Number
Create the following derived classes:
Doctor
Specialization
Experience (Years)
Consultation Fee
Nurse
Department
Shift (Day/Night)
Salary
Patient
Disease
Ward Number
Bill Amount
Functional Requirements
Create a menu-driven application.
========== Hospital Management ==========
1. Add Doctor
2. Add Nurse
3. Add Patient
4. Display Doctor Details
5. Display Nurse Details
6. Display Patient Details
7. Exit
Sample Input
Enter Choice : 1

Enter Doctor ID : 101
Enter Name : Rahul Sharma
Enter Age : 45
Enter Mobile : 9876543210
Enter Specialization : Cardiologist
Enter Experience : 18
Enter Consultation Fee : 1500
Sample Output
Doctor Added Successfully

----------- Doctor Details -----------

Doctor ID          : 101
Name               : Rahul Sharma
Age                : 45
Mobile             : 9876543210
Specialization     : Cardiologist
Experience         : 18 Years
Consultation Fee   : ₹1500'''


'''class Person:

    def __init__(self, person_id, name, age, mobile_number):
        self.person_id = person_id
        self.name = name
        self.age = age
        self.mobile_number = mobile_number


class Doctor(Person):

    def __init__(self, person_id, name, age, mobile_number, Specialization, Experience, Consultation_fee):
        super().__init__(person_id, name, age, mobile_number)
        self.Specialization = Specialization
        self.Experience = Experience
        self.Consultation_fee = Consultation_fee

    def display_doctor(self):
        print("----------- Doctor Details -----------\n")
        print("Doctor ID          :",self.person_id)
        print("Name               :",self.name)
        print("Age                :",self.age)
        print("Mobile             :",self.mobile_number)
        print("Specialization     :",self.Specialization)
        print("Experience         :",self.Experience)
        print(f"Consultation Fee   : ₹{self.Consultation_fee}")


class Nurse(Person):

    def __init__(self, person_id, name, age, mobile_number, Department, Shift, Salary):
        super().__init__(person_id, name, age, mobile_number)
        self.Department = Department
        self.Shift = Shift
        self.Salary = Salary

    def display_nurse(self):
        print("----------- Nurse Details -----------\n")
        print("Nurse ID           :",self.person_id)
        print("Name               :",self.name)
        print("Age                :",self.age)
        print("Mobile             :",self.mobile_number)
        print("Department         :",self.Department)
        print("Shift              :",self.Shift)
        print(f"Salary             : ₹{self.Salary}")        


class Patient(Person):

    def __init__(self, person_id, name, age, mobile_number, Disease, Ward_Number, Bill_Amount):
        super().__init__(person_id, name, age, mobile_number)
        self.Disease = Disease
        self.Ward_Number = Ward_Number
        self.Bill_Amount = Bill_Amount

    def display_patient(self):
        print("----------- Patient Details -----------\n")
        print("Patient ID         :",self.person_id)
        print("Name               :",self.name)
        print("Age                :",self.age)
        print("Mobile             :",self.mobile_number)
        print("Disease            :",self.Disease)
        print("Ward Number        :",self.Ward_Number)
        print(f"Bill Amount        : ₹{self.Bill_Amount}") 


while True:
    print("""\n========== Hospital Management ==========
1. Add Doctor
2. Add Nurse
3. Add Patient
4. Display Doctor Details
5. Display Nurse Details
6. Display Patient Details
7. Exit""")        
    
    choice = int(input("\nEnter your choice : "))
    print()
    match choice:

        case 1:
            idd = int(input("Enter Doctor ID : "))
            name = input("Enter Name : ")
            age = int(input("Enter Age : "))
            mobile = int(input("Enter Mobile : "))
            special = input("Enter Specialization : ")
            experience = int(input("Enter Experience (Years) : "))
            consult = int(input("Enter Consultation Fee : "))
            d = Doctor(idd, name, age, mobile, special, experience, consult)
            print("\nDoctor Added Successfully")

        case 2:
            idd = int(input("Enter Nurse ID : "))
            name = input("Enter Name : ")
            age = int(input("Enter Age : "))
            mobile = int(input("Enter Mobile : "))
            department = input("Enter Department : ")
            shift = input("Enter Shift (Day/Night) : ")
            salary = int(input("Enter Salary : "))
            n = Nurse(idd, name, age, mobile, department, shift, salary)
            print("\nNurse Added Successfully")
          
        case 3:
            idd = int(input("Enter Patient ID : "))
            name = input("Enter Name : ")
            age = int(input("Enter Age : "))
            mobile = int(input("Enter Mobile : "))
            disease = input("Enter Disease : ")
            ward = int(input("Enter Ward Number : "))
            bill = int(input("Enter Bill Amount : "))
            p = Patient(idd, name, age, mobile, disease, ward, bill)
            print("\nPatient Added Successfully")   

        case 4:
            d.display_doctor()    

        case 5:
            n.display_nurse()

        case 6:
            p.display_patient()

        case 7:
            print("Thank youuuuu.....")
            break    

        case _:
            print("Invalid choice.... ")'''
            
            
            
            
            
            
            


'''
ASSIGNMENT 2: 

Employee Payroll Management System (Method Overriding + Menu Driven)
Scenario
An IT company has three categories of employees.
Create a base class Employee.
Common Details
Employee ID
Name
Department
Derived Classes
FullTimeEmployee
Monthly Salary
Bonus
Salary Formula
Salary = Monthly Salary + Bonus
PartTimeEmployee
Hourly Rate
Total Hours Worked
Salary Formula
Salary = Hourly Rate × Hours
ContractEmployee
Project Name
Contract Amount
Salary Formula
Salary = Contract Amount
Functional Requirements
========== Payroll System ==========

1. Add Full Time Employee
2. Add Part Time Employee
3. Add Contract Employee
4. Display Full Time Salary
5. Display Part Time Salary
6. Display Contract Salary
7. Exit
Sample Input
Choice : 2

Employee ID : 205
Name : Aman Verma
Department : Testing

Hourly Rate : 350
Hours Worked : 160
Sample Output
Employee Added Successfully

Employee ID : 205
Name : Aman Verma
Department : Testing

Hourly Rate : 350
Hours Worked : 160

Total Salary : ₹56000
'''




'''
class Employee:
    def __init__(self,employee_id, name, department):
        self.employee_id = employee_id
        self.name = name
        self.department = department 

    def finalsalary(self):
        self.salary = 0    


class FullTimeEmployee(Employee):
    
    def __init__(self ,employee_id, name, department, monthly_salary, bonus):
        super().__init__(employee_id, name, department)
        self.monthly_salary = monthly_salary
        self.bonus = bonus

    def finalsalary(self):    
        self.salary = self.monthly_salary + self.bonus

    def displayfull(self):
        print("Employee ID : ",self.employee_id)
        print("Name : ",self.name)
        print("Department : ",self.department)
        print("Monthly Salary : ",self.monthly_salary)
        print("Bonus : ",self.bonus)
        print(f"Total Salary : ₹{self.salary}")


class PartTimeEmployee(Employee):
    def __init__(self, employee_id, name, department, hourly_rate, total_work_hours):
        super().__init__(employee_id, name, department)
        self.hourly_rate = hourly_rate
        self.total_work_hours = total_work_hours
        
    def finalsalary(self):    
        self.salary = self.hourly_rate * self.total_work_hours

    def displaypart(self):
        print("Employee ID : ",self.employee_id)
        print("Name : ",self.name)
        print("Department : ",self.department)
        print("Hourly Rate : ",self.hourly_rate)
        print("Total Hours Worked : ",self.total_work_hours)
        print(f"Total Salary : ₹{self.salary}")    


class ContractEmployee(Employee):
    def __init__(self, employee_id, name, department, project_name, contract_amount):
        super().__init__(employee_id, name, department)
        self.project_name = project_name
        self.contract_amount = contract_amount

    def finalsalary(self):    
        self.salary = self.contract_amount

    def displaycontract(self):
        print("Employee ID : ",self.employee_id)
        print("Name : ",self.name)
        print("Department : ",self.department)
        print("Project Name : ",self.project_name)
        print("Contract Amount : ",self.contract_amount)
        print(f"Total Salary : ₹{self.salary}")


while True:
    print("""\n========== Payroll System ==========

1. Add Full Time Employee
2. Add Part Time Employee
3. Add Contract Employee
4. Display Full Time Salary
5. Display Part Time Salary
6. Display Contract Salary
7. Exit\n""")        
    
    choice = int(input("Enter your choice: "))
    print()
    match choice:

        case 1:
            idd = int(input("Enter Employee ID : "))
            name = input("Enter Name : ")
            depart = input("Enter Department : ")
            monthly = int(input("Enter Monthly Salary : "))
            bonus = int(input("Enter Bonus : "))
            f = FullTimeEmployee(idd, name, depart, monthly, bonus)
            print("\nEmployee Added Successfully")

        case 2:
            idd = int(input("Enter Employee ID : "))
            name = input("Enter Name : ")
            depart = input("Enter Department : ")
            hourly_rate = int(input("Enter Hourly Rate : "))
            work_hour = int(input("Enter Hours Worked : "))
            p = PartTimeEmployee(idd, name, depart, hourly_rate, work_hour)
            print("\nEmployee Added Successfully")   

        case 3:
            idd = int(input("Enter Employee ID : "))
            name = input("Enter Name : ")
            depart = input("Enter Department : ")
            pro_name = input("Enter Project Name : ")
            contract_amount = int(input("Enter Contract Amount : "))
            c = ContractEmployee(idd, name, depart, pro_name, contract_amount)
            print("\nEmployee Added Successfully")

        case 4:
            f.finalsalary()
            f.displayfull()

        case 5:
            p.finalsalary()
            p.displaypart()

        case 6:
            c.finalsalary()
            c.displaycontract() 

        case 7:
            print("Thank youuu......") 
            break

        case _:
            print("invalid choice....")
'''







'''
ASSIGNMENT 3: 

Online Shopping System (Hierarchical Inheritance)
Scenario
An e-commerce company sells multiple categories of products.
Create a base class Product.
Common Details
Product ID
Product Name
Price
Derived Classes
Electronics
Brand
Warranty
Clothing
Size
Fabric Type
Grocery
Expiry Date
Weight
Functional Requirements
========== Online Shopping ==========
1. Add Electronics Product
2. Add Clothing Product
3. Add Grocery Product
4. Display Electronics
5. Display Clothing
6. Display Grocery
7. Exit
Sample Input
Choice : 1

Product ID : 501
Product Name : Laptop
Price : 65000

Brand : Dell
Warranty : 2 Years
Sample Output
Electronics Product

Product ID : 501
Product Name : Laptop
Brand : Dell
Warranty : 2 Years
Price : ₹65000
'''






'''
class Product:
    def __init__(self):
        self.product_id = int(input("Product ID : "))
        self.product_name = input("Product Name : ")
        self.price = int(input("Price : "))
        print()

class Electronics(Product):
    def details(self, brand, warranty):
        self.brand = brand
        self.warranty = warranty

    def displayelectronics(self):
        print("Electronics Product\n")    
        print("Product ID :", self.product_id)
        print("Product Name :", self.product_name)
        print("Brand :", self.brand)
        print("Warranty :", self.warranty)
        print(f"Price : ₹{self.price}")


class Clothing(Product):

    def details(self, size, fabric_type):
        self.size = size
        self.fabric_type = fabric_type

    def displayclothing(self):
        print("Clothing Product\n")    
        print("Product ID :", self.product_id)
        print("Product Name :", self.product_name)
        print("Size :", self.size)
        print("Fabric Type :", self.fabric_type)
        print(f"Price : ₹{self.price}")    


class Grocery(Product):

    def details(self, expiry_date, weight):
        self.expiry_date = expiry_date
        self.weight = weight

    def displaygrocery(self):
        print("Grocery Product\n")    
        print("Product ID :", self.product_id)
        print("Product Name :", self.product_name)
        print("Expiry Date :", self.expiry_date)
        print("Weight:", self.weight)
        print(f"Price : ₹{self.price}")  


while True:
    print("""\n========== Online Shopping ==========
1. Add Electronics Product
2. Add Clothing Product
3. Add Grocery Product
4. Display Electronics
5. Display Clothing
6. Display Grocery
7. Exit\n""")        
    
    choice = int(input("Enter choice: "))
    print()
    match choice:
        case 1:
            e = Electronics()
            brand = input("Brand : ")
            warranty = input("Warranty : ")
            e.details(brand, warranty)

        case 2:
            c = Clothing()
            size = input("Size : ")
            fabric_type = input("Fabric Type : ")
            c.details(size, fabric_type)

        case 3:
            g = Grocery()
            expiry_date = input("Expiry Date : ")
            weight = int(input("Weight : "))
            g.details(expiry_date, weight)    

        case 4:
            e.displayelectronics()

        case 5:
            c.displayclothing()

        case 6:
            g.displaygrocery()

        case 7:
            print("Thank youuu.....") 
            break

        case _:
            print("invalid choicee....")  
'''






'''
ASSIGNMENT 4:

Banking Loan Management System (Multilevel Inheritance)
Scenario
A bank wants software for loan management.
Class Hierarchy
Person
     ↓
Customer
     ↓
LoanAccount
Person
Name
Age
Mobile Number
Customer
Customer ID
Account Number
LoanAccount
Loan Amount
Interest Rate
Loan Tenure
Functional Requirements
Add Customer Loan Details
Display Loan Details
Exit
Sample Input
Customer Name : Ajay Singh
Age : 36
Mobile : 9999999999

Customer ID : C101
Account Number : 100245785

Loan Amount : 500000
Interest Rate : 8.5
Loan Tenure : 5
Sample Output
----------- Loan Details -----------

Customer Name : Ajay Singh
Customer ID : C101
Account Number : 100245785

Loan Amount : ₹500000
Interest Rate : 8.5%
Loan Tenure : 5 Years
'''





'''
class Person:
    def __init__(self, person_name, person_age, person_mobile):
        self.person_name = person_name
        self.person_age = person_age
        self.person_mobile = person_mobile

class Customer(Person):
    def __init__(self,person_name, person_age, person_mobile, customer_id, account_number):
        super().__init__(person_name, person_age, person_mobile)
        self.customer_id = customer_id
        self.account_number = account_number


class LoanAccount(Customer):
    def __init__(self, person_name, person_age, person_mobile, customer_id, account_number, loan_amount, interest_rate, loan_tenure):
        super().__init__(person_name, person_age, person_mobile, customer_id, account_number)
        self.loan_amount = loan_amount
        self.interest_rate = interest_rate
        self.loan_tenure = loan_tenure

    def display(self):
        print("----------- Loan Details -----------\n")
        print("Customer Name : ", self.person_name)
        print("Customer Age : ", self.person_age)
        print("Mobile Number : ", self.person_mobile)
        print()
        print("Customer ID : ", self.customer_id)
        print("Account Number : ", self.account_number)
        print()
        print(f"Loan Amount : ₹{self.loan_amount}")
        print(f"Interest Rate : {self.interest_rate}%")
        print(f"Loan Tenure : {self.loan_tenure} Years")



name = input("Customer Name : ")     
age = int(input("Age : "))
mobile = input("Mobile : ")
idd = input("Customer ID : ")
acc_number = int(input("Account Number : "))
loan_amount = int(input("Loan Amount : "))
interest_rate = float(input("Interest Rate : "))
loan_tenre = int(input("Loan Tenure :"))

l = LoanAccount(name, age, mobile, idd, acc_number, loan_amount, interest_rate, loan_tenre)

l.display()
'''





'''
ASSIGNMENT 5: 
School ERP System (Hierarchical Inheritance)
Scenario
A school is developing an ERP system.
Every person has common information.
Base Class
Person
Name
Age
Address
Derived Classes
Student
Roll Number
Course
Marks
Teacher
Employee ID
Subject
Salary
Principal
Office Number
Experience
Qualification
Functional Requirements
========== School ERP ==========
1. Add Student
2. Add Teacher
3. Add Principal
4. Display Student
5. Display Teacher
6. Display Principal
7. Exit
Sample Input
Choice : 1

Roll Number : 102
Name : Riya Sharma
Age : 20
Address : Indore

Course : Python Full Stack
Marks : 89
Sample Output
----------- Student Details -----------

Roll Number : 102
Name : Riya Sharma
Age : 20
Address : Indore

Course : Python Full Stack
Marks : 89
'''




class Person:
    def __init__(self, name, age, address):
        self.name = name
        self.age = age
        self.address = address


class Student(Person):
    def __init__(self, name, age, address, roll_no, course, marks):
        super().__init__(name, age, address)
        self.roll_no = roll_no
        self.course = course
        self.marks = marks
    
    def display(self):
        print("----------- Student Details -----------\n")
        print("Roll Number : ", self.roll_no)
        print("Name : ", self.name)
        print("Age : ", self.age)
        print("Address : ", self.address)
        print()
        print("Course : ", self.course)
        print("Marks : ", self.marks)



class Teacher(Person):
    def __init__(self, name, age, address, employee_id, subject, salary):
        super().__init__(name, age, address)
        self.employee_id = employee_id
        self.subject = subject
        self.salary = salary

    def display(self):
        print("----------- Teacher Details -----------\n")
        print("Employee ID : ", self.employee_id)
        print("Name : ", self.name)
        print("Age : ", self.age)
        print("Address : ", self.address)
        print()
        print("Subject : ", self.subject)
        print("Salary : ", self.salary)        


class Principal(Person):
    def __init__(self, name, age, address, office_number, experience, qualification):
        super().__init__(name, age, address)
        self.office_number = office_number
        self.experience = experience
        self.qualification = qualification

    def display(self):
        print("----------- Principal Details -----------\n")
        print("Office Number : ", self.office_number)
        print("Name : ", self.name)
        print("Age : ", self.age)
        print("Address : ", self.address)
        print()
        print("Experience : ", self.experience)
        print("Qualification : ", self.qualification)


while True:
    print("""\n========== School ERP ==========
1. Add Student
2. Add Teacher
3. Add Principal
4. Display Student
5. Display Teacher
6. Display Principal
7. Exit\n""")

    choice = int(input("Enter choice: "))
    print()
    match choice:
        case 1:
            roll = int(input("Roll Number : "))
            name = input("Name : ")
            age = int(input("Age : "))
            address = input("Address : ")
            course = input("Course : ")
            marks = int(input("Marks : "))

            s = Student(name, age, address, roll, course, marks)

        case 2:
            id = int(input("Employee ID : "))
            name = input("Name : ")
            age = int(input("Age : "))
            address = input("Address : ")
            subject = input("Subject : ")
            salary = int(input("Salary : "))

            t = Teacher(name, age, address, id, subject, salary)

        case 3:
            no = int(input("Office Number : "))
            name = input("Name : ")
            age = int(input("Age : "))
            address = input("Address : ")
            experience = input("Experience : ")
            qualification = input("Qualification : ")

            p = Principal(name, age, address, no, experience, qualification)

        case 4:
            s.display()

        case 5:
            t.display()

        case 6:
            p.display()

        case 7:
            print("Thankyouuu........")
            break

        case _:
            print("invalid choice...")                
             