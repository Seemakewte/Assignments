'''1. Smart Credit Card Approval System
A bank evaluates credit card applications based on income, credit score, employment type, and existing debt.
If income is greater than or equal to 50000, then check credit score. If credit score is greater than or equal to 750, then check debt. If debt is less than 20000, approve Premium Card; otherwise approve Gold Card. If credit score is less than 750, then check employment type. If employment is government and credit score is at least 650, approve Gold Card; otherwise reject.
If income is less than 50000, then check if income is at least 30000 and credit score is at least 700. If yes, approve Silver Card; otherwise reject.
Input:
Income = 45000
Credit Score = 720
Employment = private
Debt = 10000
Output:
Card Type = Silver Card'''    


'''income = int(input("enter income: "))
cs = int(input("enter credit score: "))
emply = input("enter employment: ")
debt = int(input("enter debt: "))

if income >= 50000 :
    if cs >= 750:
        if debt < 20000 :
            card = "Premium Card"
        else:
            card = "Gold Card"
    else:
        if emply == "Goverment" and cs >= 650 :
            card = "Gold Card"
        else:
            card = "reject"
else:
    if income >= 30000 and cs >= 700 :
        card = "Silver card"
    else:
        card = "reject"

print("Card Type:",card)'''


'''2. Hospital Emergency Priority System
A hospital assigns treatment priority based on age, severity, and insurance.
If severity is critical, then check age. If age is 60 or above, assign Immediate ICU; otherwise assign Emergency Ward.
If severity is moderate, then check insurance. If insured, assign Priority Treatment; otherwise assign General Queue.
If severity is low, then check age. If age is less than 10, assign Pediatric Priority; otherwise assign Wait.
Input:
Age = 65
Severity = critical
Insurance = yes
Output:
Treatment = Immediate ICU'''


'''age = int(input("enter age:" ))
serverity = input("enter serverity(critical/Immediate ICU/moderate/low): ")
insurance = input("enter insurance(yes/no): ")


if serverity == "critical" :
    if age >= 60 :
        ser = "Immediate ICU"
    else:
        ser = "Emergency Ward"
elif serverity == "moderate" :
    if Insurance == "yes" :
        ser = "Priority Treatment"
    else:
        ser = "General Queue"
elif serverity == "low" :
    if age < 10 :
        ser = "Pediatric Priority"
    else:
        ser = "Wait"

print("Treatment:",ser)'''

'''3. Smart Scholarship Allocation System
A scholarship is provided based on marks, family income, and category.
If marks are 85 or above, then check income. If income is less than or equal to 300000, then check category. If category is not general, give Full Scholarship; otherwise give 75% Scholarship. If income is above 300000, give 50% Scholarship.
If marks are between 70 and 84, then check income. If income is less than or equal to 200000, give 50% Scholarship; otherwise give 25% Scholarship.
If marks are below 70, no scholarship is given.
Input:
Marks = 88
Income = 250000
Category = OBC
Output:
Scholarship = Full Scholarship'''



'''marks = int(input("enter marks: "))
income = int(input("enter income: "))
category = input("enter cattegory (obc/sc/st/general): ")

if marks >= 85 :
    if income <= 300000 :
        if category != "general" :
            scl = "Full Scholarship"
        else:
            scl = income * 0.75 
    else: 
        scl = income * 0.50
elif marks >= 70 and marks <= 84 :
    if income <= 200000 :
        scl = income * 0.50
    else:
        scl = income * 0.25
elif marks < 70 :
    scl = "NO scholarship "
print("Scholarship:",scl)'''

'''4. Airline Ticket Pricing Engine
An airline calculates ticket price based on class, distance, and booking time.
If class is business, then check distance. If distance is greater than 1000, price is 8000; otherwise 5000.
If class is economy, then check distance. If distance is greater than 1000, then check booking time. If booking is early, price is 4000; otherwise 5000. If distance is less than or equal to 1000, price is 2500.
Input:
Class = economy
Distance = 1200
Booking = early
Output:
Ticket Price = 4000'''


'''cls = input("enter class(business/economy): ")
dist = int(input("enter distance: "))
booking = input("enter booking (early): ")

if cls == "business" :
    if dist > 1000 :
        price = 8000 
    else:
        price = 5000
elif cls == "economy" :
    if dist > 1000 :
        if booking == "early" :
            price = 4000
        else:
            price = 5000
    else:
        price = 2500

print("Ticket Price:",price)'''



'''5. Smart Exam Evaluation System

A student’s result depends on marks, attendance, and internal score.

If marks are 40 or above, then check attendance. If attendance is 75 or above, then check internal marks. If internal is 20 or above, result is Pass; otherwise Grace Pass. If attendance is below 75, result is Detained.

If marks are below 40, then check if marks are at least 35 and internal is at least 25. If yes, result is Reappear; otherwise Fail.

Input:
Marks = 38
Attendance = 80
Internal = 26
Output:
Result = Reappear'''

'''marks = int(input("enter marks: "))
atten = int(input("enter attendance: "))
inter = int(input("enter intrenal: "))

if marks >= 40 :
    if atten >= 75 :
        if inter >= 20 :
            result = "Pass"
        else:
            result = "Grace pass"
    else:
        result = "detained"
else:
    if marks >= 35 and inter >= 25 :
        result = "Reappear"
    else:
        result = "Fail"
        
print("Result:",result)'''



'''6. Banking Fraud Detection System

A bank checks fraud risk based on transaction amount, location, device, and transaction count.

If amount is greater than or equal to 50000, then check location. If location is international, then check device. If device is new, then check transaction count. If transactions are more than 3, mark High Risk (Block); otherwise Medium Risk. If device is not new, mark Medium Risk.

If location is domestic, then check transaction count. If more than 5, mark Medium Risk; otherwise Low Risk.

If amount is less than 50000, then check unusual activity. If yes, then check device. If device is new, mark Medium Risk; otherwise Low Risk. If no unusual activity, mark Safe.

Input:
Amount = 70000
Location = international
Device = new
Transactions = 4

Output:
Risk Level = High Risk (Blocked)'''


'''amount = int(input("enter amount: "))
location = input("enter location(international/demostic): ")
devicec = input("enter device(new): ")
trans = int(input("enter transaction: "))

if amount >= 50000 :
    if location == "international" :
        if device == "new" :
            if trans > 3 :
                risk = "High Risk(Block)"
            else: 
                risk = "Medium Risk"
        else:
            risk = "Medium Risk"
    else:'''
            





























'''7. University Result Classification System

A university assigns final class based on marks, backlog, and project score.

If marks are 75 or above, then check backlog. If backlog is 0, then check project score. If project score is 80 or above, assign First Class with Distinction; otherwise First Class. If backlog is not 0, assign First Class.

If marks are between 60 and 74, then check backlog. If backlog is less than or equal to 2, assign Second Class; otherwise Pass Class.

If marks are between 50 and 59, assign Pass. Otherwise Fail.

Input:
Marks = 78
Backlogs = 0
Project = 85

Output:
Result = First Class with Distinction'''

'''marks = int(input("enter marks: "))
back = int(input("enter backlog: "))
project = int(input("enter project: "))

if marks >= 75 : 
    if back == 0 :
        if project >= 80 :
            result = "First Class with Distinction "
        else:
            result = "First Class"
    else:
        result = "First Class"
else:
    if marks >= 60 and marks <= 74 :
        if back <= 2 :
            result = "Second class"
        else:
            result = "Pass Class"
    else:
        if marks >= 50 and marks <= 59 :
            result = "Pass"
        else:
            result = "Fail"

print("Result:",result)'''


'''8. E-Commerce Dynamic Pricing System
An e-commerce system gives discount based on demand, stock, user type, and festival.
If demand is 80 or above, then check stock. If stock is less than 50, then check user type. If user is premium, then check festival. If festival is yes, give 20% discount; otherwise 10%. If user is not premium, no discount. If stock is 50 or more, give 5% discount.
If demand is between 40 and 79, then check festival. If yes, give 10% discount; otherwise no discount.
If demand is below 40, then check stock. If stock is greater than 200, give 15% discount; otherwise no discount.
Input:
Demand = 85
Stock = 40
User Type = premium
Festival = yes
Output:
Discount = 20%'''

'''demand = int(input("enter demand: "))
stock =int(input("enter stock: "))
user = input("enter usre type(premium):")
fest = input("enter festival(Y/N): ")

if demand >= 80 :
    if stock < 50 :
        if user == "premium" :
            if fest == "Y" :
                disc = "20%"
            else:
                disc = "10%"
        else:
            disc = "no discount" 
    else:
        disc = "5%"
else:
    if demand >= 40 and demand <= 79 :
        if fest == "Y" :
            disc = "10%"
        else:
            disc = "no discount"
    else:
        if stock > 200 :
            disc = "15%"
        else:
            disc = "no discount"  

print("Discount:",disc) '''

'''9. Smart Loan Eligibility System

A bank approves loans based on salary, age, credit score, and EMI.

If salary is 40000 or above, then check age. If age is between 21 and 60, then check credit score. If credit score is 750 or above, then check EMI. If EMI is less than or equal to 40% of salary, approve at 8%; otherwise approve at 10%. If credit score is below 750, then check if it is at least 650. If yes, approve at 12%; otherwise reject.

If salary is below 40000, then check if salary is at least 25000 and credit score is at least 700. If yes, approve at 13%; otherwise reject.

Input:
Salary = 50000
Age = 30
Credit Score = 760
EMI = 18000

Output:
Loan Status = Approved at 8%'''


'''salary = int(input("enter salary: "))
age = int(input("enter age: "))
cs = int(input("enter credit score: "))
emi = int(input("enter emi: "))

if salary >= 40000 :
    if age >=21 and age <= 60:
        if cs >= 750 :
            if emi <= 0.40 * salary :
                ls = "approve at 8%"
            else:
                ls = "approve at 10%"
        else:
            if cs >= 650 :
                ls = "approve at 12%"
            else:                   
                ls = "rejected"
    else:
        ls = "rejected"
else:
    if salary >= 25000 and cs >= 700 :
        ls = "approve at 13%"   
    else:
        ls = "rejected" 
print("Loan Status:",ls) '''    


'''10. Military Recruitment Fitness System

Selection is based on age, BMI, running time, and medical condition.

If age is between 18 and 25, then check BMI. If BMI is between 18 and 25, then check running time. If running time is less than or equal to 15 minutes, then check medical. If medical is fit, select; otherwise medical reject. If running time is more than 15, physical fail. If BMI is not in range, BMI fail.

If age is between 26 and 30, then check running time and medical. If running time is less than or equal to 14 and medical is fit, conditional selection; otherwise reject.

If age is above 30 or below 18, not eligible.

Input:
Age = 23
BMI = 22
Running Time = 14
Medical = fit

Output:
Selection Status = Selected'''

'''age = int(input("enter age: "))
bmi = int(input("enter bmi: "))
runtime = int(input("enter running time(min): "))
medical = input("enter medical: ")

if age >= 18 and age <= 25 :
    if bmi >=18 and  bmi <= 25 :
        if runtime <= 15 :
            if medical == "fit" :
                status = "select"    
            else:
                status = "reject"
        else:
            status = "Physical fail"
    else:
        status = "BMI fail"
else:
    if age >= 26 and age <= 30 :
        if runtime <= 14 and medical == "fit" :
            status = "conditional selection"
        else:
            status = "reject" 
    else:
        status = "not eligible"

print("Selection Status:",status)'''   





















