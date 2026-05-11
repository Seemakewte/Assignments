'''QUESTION1 Restaurant Bill Split
a group of two friends went to a restaurant adds GST and service charge to the bill,and then the total is divide equally.
Input:
Total bill amount = 2500
GST = 5%
Service charge = 10%
Number of friends = 4'''

'''bill = float(input("Enter total bill: "))
gst = float(input("Enter GST %: ")) / 100
service_charge = float(input("Enter Service Charge %: ")) / 100
friends = int(input("Enter number of friends: "))
final_bill = bill + (bill * gst) + (bill * service_charge)
each_person = final_bill / friends
print("Final Bill =", final_bill)
print("Each Person Pays =", each_person)'''

'''QUE2 Mobile EMI Calculation
You purchased a mobile phone using EMI. After paying a down payment, the remaining amount includes interest and is divided into monthly installments.'''


'''moible_price = float(input("Enter mobile price: "))
down_pay = float(input("Enter down payment: "))
rate = float(input("Enter interest rate %: ")) / 100
months = int(input("Enter months: "))

remaining = moible_price - down_pay
total = remaining + (remaining * rate)
emi = total / months

print("Remaining Amount =", remaining)
print("Total with Interest =", total)
print("Monthly EMI =", emi)'''


'''QUE3  Student Marks Analysis
A student wants to calculate total marks, average, and percentage from 5 subjects.'''
 

'''m1 = float(input("enter marks 1 : "))
m2 = float(input("enter marks 2 : "))
m3 = float(input("enter marks 3 : "))
m4 = float(input("enter marks 4 : "))
m5 = float(input("enter marks 5 : "))

Total = m1 + m2 + m3 + m4 + m5
Average = Total / 5
Percentage = Average

print("Total : ", Total)
print("Average : ", Average)
print("Percentage :", Percentage)'''

'''QUE4 Travel Distance Calculation
A person is traveling at a constant speed. Time is given in hours and minutes. Convert total time into hours and calculate distance.'''

'''speed = float(input("enter the speed (km / hr) : "))
hours = int(input("enter hours : "))
minutes = int(input("enter minutes : "))

time = hours + (minutes / 60)
distance = speed * time
print("Total Time =", time)
print("Distance =", distance)'''


'''QUE5 Salary Breakdown
An employee wants to calculate salary per day and per hour.'''

'''salary = float(input("enter monthly salary : "))
days = int(input("enter working days : "))
hours = int(input("enter working hours pre day : "))
per_day = salary / days
per_hour = per_day / hours
print("salary per day : ", per_day)
print("salary per hour : ", per_hour)'''

'''QUE6 Data Storage Conversion
A user wants to convert data from GB into MB and KB.'''

'''gb = float(input("Enter data in GB: "))

mb = gb * 1024
kb = mb * 1024

print("In MB =", mb)
print("In KB =", kb)'''

'''QUE 7 Cricket Run Rate
In cricket, overs are given in decimal format (e.g., 48.3 means 48 overs and 3 balls). Convert overs into total balls and calculate run rate.'''

'''runs = float(input("Enter total runs : "))
overs = float(input("Enter overs : "))

total_balls = int(overs) * 6 + (overs - int(overs)) * 10
run_rate = runs / (total_balls / 6)

print("Total Balls =", int(total_balls))
print("Run Rate =", round(run_rate, 2))'''


'''QUE 8 Compound Interest
A person invests money in a bank that provides compound interest annually.'''

'''p = float(input("Enter principal: "))
r = float(input("Enter rate %: ")) / 100
t = float(input("Enter time (years): "))

amount = p * (1 + r) ** t

print("Amount after interest =", amount)'''


'''QUE 9 Petrol Cost Calculation
You traveled a certain distance. Based on mileage and petrol price, calculate fuel used and total cost.'''

'''distance = float(input("Enter distance: "))
mileage = float(input("Enter mileage: "))
price = float(input("Enter petrol price per litre: "))

petrol = distance / mileage
cost = petrol * price

print("Petrol Used =", petrol)
print("Total Cost =", cost)'''

'''Time Conversion
Convert total seconds into hours, minutes, and seconds.'''

'''seconds = int(input("Enter total seconds: "))

hours = seconds // 3600
minutes = (seconds % 3600) // 60
secs = seconds % 60

print("Hours =", hours)
print("Minutes =", minutes)
print("Seconds =", secs)'''


'''QUE11 Expression Evaluation
A billing system applies nested calculations with discounts and extra charges using brackets and unary operators.'''


'''a = 50 + (10 * (+(2**3))) / 4 - (-6 % 4)
print(a)'''


'''QUE12 Expression Evaluation
A gaming score system calculates bonus points using exponent and applies penalties using unary negative values and brackets.'''

'''a = 100 - (20 * (3**2)) + (40 / (+5)) - (-3)
print(a)'''

'''QUE13 Expression Evaluation
A shopping application applies offers using exponent and grouped calculations with unary adjustments.'''

'''a = 25 + (5 * (6**2) // 3) - (-(8 % 5)) + (+2)
print(a)'''

'''QUE14 Expression Evaluation
A travel fare calculator computes total fare using grouped operations, power calculations, and unary adjustments.'''

'''a = (80 / (4 * 2)) * (+(2**2)) + 15 - (-(9 % 2))
print(a)'''

'''QUE15 Expression Evaluation

An electricity billing system uses nested brackets, exponent-based scaling, and unary corrections.'''

'''a = 60 + (12 * (2**3) // (+(4))) - (-(10 % 3))
print(a)'''

'''QUE16 Expression Evaluation
A performance evaluation system calculates final score using grouped operations, exponent, division, and unary adjustments.'''


'''a = 45 + (15 * (2**2)) - (20 / (+(5))) + (-(7 % 3))
print(a)'''






















































