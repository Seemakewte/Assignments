'''1.Leap Year Event Scheduler – Multi-Year Analysis System

A city event management system schedules special festivals only in leap years.

To plan future events, the system analyzes multiple years instead of just one.

Write a program to:

- Read start year and end year from user
- For every year in the range, check whether it is a Leap Year or Not 
- Apply rules:
    - Divisible by 4 → Leap Year candidate  
    - Divisible by 100 → Not Leap Year  
    - Divisible by 400 → Leap Year  

- If leap year → print year with "Event Scheduled"
- Else → print year with "No Event"

- After checking all years:
    - Count total leap years
    - Print total events scheduled

Input:
2000
2005

Output:
2000 → Event Scheduled
2001 → No Event
2002 → No Event
2003 → No Event
2004 → Event Scheduled
2005 → No Event

Total Leap Years = 2
Total Events Scheduled = 2'''

'''start_yr = int(input("Enter start year: "))
end_yr = int(input("Enter end year: "))
count = 0

#for year in range(start_yr,end_yr+1):
#while year>= start_yr and year <=end_yr:
    if year % 4 == 0:   
        if year % 100 == 0:   
            if year % 400 == 0:  
                print(year, "-->Event Scheduled")
                count += 1
            else:
                print(year, "-->No Event")
        else:
            print(year, "-->Event Scheduled")
            count += 1
    else:
        print(year, "-->No Event")
        break 
print("Total leap year:",count)
print("Total Events Scheduled:",count)'''


'''2.
Fibonacci Series Generator
A learning app helps students understand number patterns. One of the most important patterns is the Fibonacci series, where each number is the sum of the previous two numbers.
The series starts with:
0 1
Write a program to:
- Read a number n (number of terms)
- Print the Fibonacci series up to n terms using a loop

Input:
7
Output:
0 1 1 2 3 5 8'''

'''n = int(input("Enter Number: "))
a=0
b=1
i=0
while i < n:
#for i in range(n):
    print(a,end=" ")
    c=a+b
    a=b
    b=c
    i+=1'''

'''3.
Fibonacci Population Growth Tracker

A wildlife research team is studying the growth of a rare species.  
They observe that the population follows a Fibonacci pattern:

- Month 1 → 0 animals  
- Month 2 → 1 animal  
- Every next month → sum of previous two months  
The researchers want to analyze the growth pattern.
Write a program to:
- Read number of months n
- Generate Fibonacci series up to n months using loop
- Print population for each month
- Find total population observed
- Count how many months population exceeded 5
Input:
8
Output:
Population Growth:
0 1 1 2 3 5 8 13

Total Population = 33
Months with Population >5=2'''

'''n = int(input("Enter Number of Months: "))
a = 0
b = 1

total = 0
count = 0
i = 0
print("Population growth: ")
while i < n :
#for i in range(n):
    print(a,end=" ")
    
    total+=a
   
    if a >5 :
        count+=1
    c=a+b
    a=b 
    b=c
    i+=1
print("\n\nTotal Population:",total)
print("Months with Population > 5:",count)'''  

'''4.Spy Number Detector

A cybersecurity system flags special numeric codes.

A number is called a Spy Number if:
Sum of digits = Product of digits

Write a program to check whether the entered number is Spy Number or Not.

Input:
1124

Output:
Spy Number'''


'''n = int(input("Enter Number: "))
temp = n
sum = 0
prod = 1
count = 0

#for digit in str(n):
#    d = int(digit)
#   sum+=d
#   prod*=d


while temp > 0:
    digit = temp % 10
    sum += digit
    prod *= digit
    temp = temp // 10
    
if sum == prod :
    print("Spy Number")
        
else:
    print("Not Spy")'''

'''5.Automorphic Number Lock

A high-security digital locker validates access codes using a special mathematical rule.

When a user enters a numeric code, the system squares the number and checks whether the last digits of the square match the original number.
 If it matches, the code is considered valid.

An Automorphic Number is a number whose square ends with the same number.

Task:
Write a Python program to check whether a given number is an Automorphic Number or not.

Example:
Input:
25

Output:
Automorphic Number'''

'''n = int(input("Enter number: "))

square = n * n

temp = n
digits = 0

#while temp > 0:
#    digits += 1
#   temp = temp // 10

for i in str(n):
    digits += 1


if square % (10 ** digits) == n:
    print("Automorphic Number")
else:
    print("Not Automorphic Number")'''
 
'''6.Buzz Number Detector 
A gaming system includes a special feature to identify “Buzz Numbers” for unlocking bonus rewards. Whenever a player enters a number, the system evaluates it using a predefined mathematical rule before granting access to hidden features.
A number is considered a Buzz Number if it satisfies at least one of the following conditions:

* The number is divisible by 7, OR
* The number ends with the digit 7

If the number satisfies any one of these conditions, it is treated as a valid Buzz Number and the player receives a reward. Otherwise, the system rejects the number.
Task:
Write a Python program to check whether a given number is a Buzz Number or not.
Example:
Input:
27
Output:
Buzz Number'''

'''n = int(input("Enter Number: "))

if n % 7 == 0 or n % 10 == 7:
    print("Buzz Number")

else:
    print("Not Buzz Number")'''


'''7.Adam Number Verification System – Question
A high-security digital system is designed to validate special mirrored numbers known as Adam Numbers before granting access to sensitive data.
When a user enters a numeric code, the system performs a dual verification process:
* It calculates the square of the entered number.
* It reverses the number and calculates the square of the reversed value.
* Finally, it checks whether both results are mirror images (reverses) of each other.
A number is called an Adam Number if:
The square of the number and the square of its reverse are reverses of each other.
Task:
Write a Python program to check whether a given number is an Adam Number or not.

Examples:

Input:
12
Output:
Adam Number

Input:
13
Output:
Not an Adam Number

Input:
11
Output:
Adam Number

Example:12 → 12² = 144, reverse(12) = 21 → 21² = 441 → reverse of 144'''

'''n = int(input("Enter number: "))

temp = n
rev = 0

#while temp > 0:
#    digit = temp % 10
#    rev = rev * 10 + digit
#    temp = temp // 10

for i in range(len(str(n))):
    digit = temp % 10
    rev = rev * 10 + digit
    temp = temp // 10


sq_n = n * n
sq_rev = rev * rev

temp = sq_n
rev_sq = 0

#while temp > 0:
#   digit = temp % 10
#    rev_sq = rev_sq * 10 + digit
#    temp = temp // 10

for i in range(len(str(sq_n))):
    digit = temp % 10
    rev_sq = rev_sq * 10 + digit
    temp = temp // 10
 
if rev_sq == sq_rev:
    print("Adam Number")
else:
    print("Not an Adam Number")'''

'''8.Trimorphic Number Analyzer
A coding system checks cube-based patterns.
A Trimorphic Number:
Cube of number ends with the same number.
Example:
4³ = 64
Write a program to check Trimorphic Number.
Input:
4
Output:
Trimorphic Number'''
  

'''n = int(input("Enter Number: "))

cube = n*n*n
temp = n
digits = 0
#for i in str(n):
#    digits += 1

while temp > 0:
    digits += 1
    temp = temp // 10

if cube % (10 ** digits) == n:
    print("Trimorphic Number")
else:
    print("Not a Trimorphic Number")'''


'''9.Abundant Number Detector

A financial system analyzes surplus numbers.

An Abundant Number:
Sum of proper factors > number

Write a program to check Abundant Number.

Input:
12

Output:
Abundant Number'''

'''n = int(input("Enter number: "))

i = 1
sum_fact = 0

while i < n:
    if n % i == 0:
        sum_fact += i
    i += 1

for i in range(1, n):
    if n % i == 0:
        sum_fact += i

if sum_fact > n:
    print("Abundant Number")
else:
    print("Not an Abundant Number")'''

'''10.Electricity Bill Processing System (Multi-House)
An electricity board processes bills for multiple houses in a society.
Write a program to:
- Read number of houses n
- For each house:
    - Read units consumed
    - Calculate bill using slab rates:

        First 100 units      → ₹5 per unit  
        Next 100 units      → ₹7 per unit  
        Above 200 units     → ₹10 per unit  

    - Apply conditions:
        - If bill > ₹2000 → add 10% surcharge  
        - If units < 50 → give ₹100 subsidy  

    - Print bill for each house

- After processing all houses:
    - Print total bill collected
    - Print highest bill

Input:
3
120
250
40

Output:
House 1 Bill = 640
House 2 Bill = 1700
House 3 Bill = 100

Total Collection = 2440
Highest Bill = 1700'''


'''n = int(input("Enter number of houses: "))

total = 0
highest = 0

for i in range(1, n + 1):
    units = int(input(f"Enter units for House {i}: "))

    if units <= 100:
        bill = units * 5
    elif units <= 200:
        bill = 100 * 5 + (units - 100) * 7
    else:
        bill = 100 * 5 + 100 * 7 + (units - 200) * 10

    if bill > 2000:
        bill += bill * 0.10

    if units < 50:
        bill -= 100

    print(f"House {i} Bill = {int(bill)}")

    total += bill

    if bill > highest:
        highest = bill

print("Total Collection =", int(total))
print("Highest Bill =", int(highest))'''































