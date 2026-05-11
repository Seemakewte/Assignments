'''Assignment 1: Speed Calculator

Write a Python program that:

Accepts distance (in km) and time (in hours).
Calculates speed.'''


'''distance = float(input("Enter distance (km): "))
time = float(input("Enter time (hours): "))

speed = distance / time

print("Speed =", speed, "km/h")'''


'''Assignment 2: Salary Calculator

Write a Python program that:

Accepts daily wage and number of days.
Calculates total salary.'''

'''wage = float(input("Enter daily wage: "))
days = int(input("Enter number of days: "))

salary = wage * days

print("Salary =", salary)'''



'''Assignment 3: Electricity Bill Calculator

Write a Python program that:

Accepts number of units.
Calculates bill (₹6 per unit).'''


'''units = int(input("Enter units: "))

bill = units * 6

print("Bill =", bill)'''

 

'''assignment 4: Area of Rectangle

Write a Python program that:Accepts length and breadth.Calculates area.'''



'''length = float(input("Enter length: "))
breadth = float(input("Enter breadth: "))

area = length * breadth

print("Area =", area)'''



'''Assignment 5: Average Marks Calculator

Write a Python program that:Accepts marks of 3 subjects.Calculates average.'''

'''m1 = float(input("Enter marks 1: "))
m2 = float(input("Enter marks 2: "))
m3 = float(input("Enter marks 3: "))

avg = (m1 + m2 + m3) / 3

print("Average =", avg)'''



'''Assignment 6: Discount Calculator

Write a Python program that:
Accepts total amount.Calculates 10% discount and final price.'''

'''amount = float(input("Enter amount: "))

discount = (amount * 10) / 100
final = amount - discount

print("Discount =", discount)
print("Final =", final)'''



'''Assignment 7: Circle Area Calculator

Write a Python program that:Accepts radius.Calculates area of circle.'''

'''radius = float(input("Enter radius: "))

area = 3.14 * radius * radius

print("Area =", area)'''


'''Assignment 8: Data Storage Converter

Write a Python program that:Accepts value in MB.Converts into GB.'''

'''mb = float(input("Enter MB: "))

gb = mb / 1024

print("GB =", gb)'''


'''Assignment 9: Fuel Cost Calculator

Write a Python program that:
Accepts distance (km), mileage (km/litre), and petrol price.
Calculates total fuel cost.'''

'''distance = float(input("Enter distance: "))
mileage = float(input("Enter mileage: "))
price = float(input("Enter petrol price: "))

fuel = distance / mileage
cost = fuel * price

print("Cost =", cost)'''


'''Assignment 10: Percentage Calculator

Write a Python program that:Accepts total marks and obtained marks.
Calculates percentage.'''


'''total = float(input("Enter total marks: "))
obtained = float(input("Enter obtained marks: "))

percentage = (obtained / total) * 100

print("Percentage =", percentage, "%")'''


'''Assignment 11: Time Duration Adder

Write a Python program that:Accepts hours, minutes, seconds.
Converts into total seconds.'''

'''h = int(input("Enter hours: "))
m = int(input("Enter minutes: "))
s = int(input("Enter seconds: "))

total = (h * 3600) + (m * 60) + s

print("Total Seconds =", total)'''


'''Assignment 12: Change Return System
Write a Python program that:
Accepts amount.Calculates ₹100, ₹50, ₹10 notes.'''


'''amount = int(input("Enter amount: "))

hundred = amount // 100
rem = amount % 100

fifty = rem // 50
rem = rem % 50

ten = rem // 10

print("₹100 x", hundred)
print("₹50 x", fifty)
print("₹10 x", ten)'''


'''Assignment 13: Compound Interest Calculator

Write a Python program that:  Accepts principal, rate, and time.
Calculates compound interest.'''


'''p = float(input("Enter principal: "))
r = float(input("Enter rate: "))
t = float(input("Enter time: "))

amount = p * (1 + r/100) ** t
ci = amount - p

print("Amount =", amount)
print("Compound Interest =", ci)'''



'''Assignment 14: Simple Profit or Loss Calculator
Write a Python program that:
Accepts cost price and selling price.
Calculates profit/loss and percentage.'''


'''cp = float(input("Enter cost price: "))
sp = float(input("Enter selling price: "))

if sp > cp:
    profit = sp - cp
    percent = (profit / cp) * 100
    print("Profit =", profit)
    print("Profit % =", percent)
else:
    loss = cp - sp
    percent = (loss / cp) * 100
    print("Loss =", loss)
    print("Loss % =", percent)'''


'''Assignment 15: Average Speed for Multiple Trips
Write a Python program that:Accepts distance1, time1, distance2, time2.
Calculates average speed.'''


'''d1 = float(input("Enter distance1: "))
t1 = float(input("Enter time1: "))
d2 = float(input("Enter distance2: "))
t2 = float(input("Enter time2: "))

total_distance = d1 + d2
total_time = t1 + t2

avg_speed = total_distance / total_time

print("Average Speed =", avg_speed, "km/h")'''































