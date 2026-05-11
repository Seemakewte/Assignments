
'''Assignment 1: Time Converter

An event management company is developing a scheduling system. One of the key tasks is converting the duration of events from total seconds (which their sensor system records) into a more human-readable format of hours, minutes, and seconds.

Write a Python program that:
- Accepts the total event duration in seconds as input.
- Calculates how many hours, minutes, and seconds it corresponds to.
- Displays the output in the format:
  Hours: x, Minutes: y, Seconds: z'''


'''seconds = int(input("Enter total seconds: "))

hours = seconds // 3600
remaining = seconds % 3600
minutes = remaining // 60
secs = remaining % 60

print("Hours:", hours, "Minutes:", minutes, "Seconds:", secs)'''

'''Assignment 2 : Lifetime Calculator

you are developing a feature for a health and wellness mobile app that helps users understand how long they've been alive in a more tangible way.

Write a Python program that:
- Accepts the user’s age in years as input.
- Calculates the approximate number of:
  Days lived (1 year = 365 days)
  Hours lived
  Minutes lived
- Displays the output in the format:

You've lived approximately:
Days: xxx
Hours: yyy
Minutes: zzz'''


'''age = int(input("Enter your age in years: "))

days = age * 365
hours = days * 24
minutes = hours * 60

print("You've lived approximately:")
print("Days:", days)
print("Hours:", hours)
print("Minutes:", minutes)'''


'''assignment 3:Split the Bill
You and your friends went out to eat. The bill was quite high and you want to split it evenly.

Write a Python program that:
- Accepts the total bill amount.
- Accepts the number of friends.
- Displays how much each person should pay.'''


'''bill = float(input("Enter total bill: "))
friends = int(input("Enter number of friends: "))

each = bill / friends

print("Each should pay =", each)'''


'''Assignment 4: Travel Fare Calculator

A cab company charges ₹15 per kilometer.

Write a Python program that:
- Accepts the number of kilometers traveled.
- Calculates the total fare.
- Displays the result.'''

'''distance = float(input("Enter distance (km): "))

fare = distance * 15

print("Total fare = ₹", fare)'''


'''Assignment 5: Shopping Tax Calculator
Your shopping cart total doesn’t include tax. A 12% GST is applied.

Write a Python program that:
- Accepts the cart total amount.
- Calculates 12% tax.
- Displays the tax and final total amount.'''


'''amount = float(input("Enter cart amount: "))

tax = (amount * 12) / 100
total = amount + tax

print("Tax = ₹", tax)
print("Total = ₹", total)'''
  

'''Assignment 6: Smart Coin Machine

You insert an amount into a vending machine. It returns coins using the largest denominations possible (₹10 and ₹5).

Write a Python program that:
- Accepts the total amount.
- Calculates how many ₹10 coins and ₹5 coins will be dispensed.
- Displays the result.'''


'''amount = int(input("Enter amount: "))

ten = amount // 10
remaining = amount % 10
five = remaining // 5

print("₹10 x", ten, " ₹5 x", five)'''


'''Assignment 7: Temperature Converter
A weather application needs to convert temperature from Celsius to Fahrenheit.

Write a Python program that:
- Accepts temperature in Celsius as input.
- Converts it to Fahrenheit using the formula:
  F = (C × 9/5) + 32
- Displays the result.'''


'''celsius = float(input("Enter temperature in Celsius: "))

fahrenheit = (celsius * 9/5) + 32

print("Fahrenheit =", fahrenheit)'''

'''Assignment 8: Simple Interest Calculator
A bank wants to help customers calculate the simple interest on their savings.
Write a Python program that:
- Accepts principal amount, rate of interest, and time (in years) as input.
- Calculates the simple interest using the formula:
  SI = (P × R × T) / 100
- Displays the simple interest.'''

'''p = float(input("Enter principal: "))
r = float(input("Enter rate: "))
t = float(input("Enter time (years): "))

si = (p * r * t) / 100

print("Simple Interest =", si)'''































