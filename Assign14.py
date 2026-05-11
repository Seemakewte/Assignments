'''1. Triple Operation Prime Verification System
A cybersecurity company generates a security score from entered access code.
Write a program to:
- Find sum of digits of the number
- Reverse the number
- Find absolute difference between original number and reverse
- Add digit sum and difference
- Check whether final result is Prime or Not Prime
Input:
4215
Output:
Sum of Digits = 12
Reverse = 5124
Difference = 909
Final Result = 921
Not Prime'''

'''n = int(input("Enter a number: "))
original = n
sum = 0
rev = 0
while n > 0:
    rem = n % 10
    sum+=rem
    rev = rev * 10 + rem
    n //= 10

diff =abs(original - rev)
final =sum+diff

print("sum of digit:",sum)
print("reverse number:",rev)
print("difference:",diff)
print("final result:",final)

if final < 2:
    print("Not Prime")
else:
    i = 2
    while i < final:
        if final % i == 0:
            print("Not Prime")
            break
        i += 1
    else:
        print("Prime")'''

'''2. Multi Stage Prime Lock System
A smart locker opens only if final derived number is prime.

Write a program to:

- Find sum of digits
- Find product of digits
- Find difference between product and sum
- Count digits in difference
- Add digit count to difference
- Check whether final result is Prime or Not

Input:
234

Output:
Sum = 9
Product = 24
Difference = 15
Digits = 2
Final Result = 17
Prime'''

'''n = int(input("Enter a number: "))
sum = 0
product = 1
temp = n
while n > 0:
    rem = n % 10
    sum += rem
    product *= rem
    n //= 10
diff = product - sum

count = 0
d = diff
while d > 0:
    rem = d % 10
    count += 1
    d=d//10

final = diff + count

print("Sum of digits:",sum)
print("Product:",product)
print("Difference:",diff)
print("Count:",count)
print("Final Result:",final)

if final < 2:
    print("Not Prime")
else:
    i = 2
    while i < final:
        if final % i == 0:
            print("Not Prime")
            break
        i += 1
    else:
        print("Prime")'''

'''3. Perfect Number Reward System
A gaming company rewards users if entered number is a Perfect Number.
(Perfect Number = sum of proper factors equals number)
Write a program using for-else loop to:
- Find sum of proper factors
- If sum equals number print Reward Unlocked
- Else print Try Again
Input:
6
Output:
Reward Unlocked'''

'''n = int(input("Input: "))
sum = 0

for i in range(1,n):
    if i % 2 == 0:
        sum += i

    if sum > n:
        print("Try Again")
        break
else:
    if sum == n:
        print("Reward Unlocked")
    else:
        print("Try Again")'''

'''4.Unique Digit Security Scanner
A smart locker accepts only numbers whose all digits are unique.
Write a program using for-else loop to:
- Check every digit
- If any repeated digit found reject
- Else accept
Input:
57294
Output:
Valid Unique Code'''

'''n = int(input("Enter a number: "))

digits = str(n)

for i in range(len(digits)):
    for j in range(i + 1, len(digits)):
        if digits[i] == digits[j]:
            print("Invalid Code")
            break
    else:
        continue
    break
else:
    print("Valid Unique Code")'''


'''5.Number Stability Analyzer
A science lab studies whether digits are in increasing order.
Write a program using for-else loop:
- If every next digit is greater than previous print Stable Number
- Else Unstable Number
Input:
12359
Output:
Stable Number'''

'''n = input("Enter a number: ")

for i in range(len(n) - 1):
    if n[i+1] > n[i]:
        continue
    else:
        print("Unstable Number")
        break
else:
    print("Stable Number")'''

'''6.Next Prime Cabin Number Generator
A luxury hotel gives only prime numbered cabins to VIP guests.
Manager enters the last allotted cabin number.
System must find the next available prime cabin number.
Write a program using loops.
Input:
24
Output:
Next Prime Cabin = 29'''

'''n = int(input("Enter last cabin number: "))
num = n + 1

while True:
    for i in range(2, num):
        if num % i == 0:
            break
    else:
        print("Next Prime Cabin =", num)
        break

    num += 1'''

'''7.Alternate Digit Prime Checker
A math lab adds alternate digits from right side.
Write a program to:
- Find sum of alternate digits
- Check whether sum is Prime or Not
Input:
12345
Output:
Alternate Sum = 9
Not Prime'''

'''n = int(input("Enter a number: "))

sum = 0

while n > 0:
    digit = n % 10
    sum += digit
    n //= 10

    if n > 0:
        n //= 10

print("Alternate Sum =", sum)

for i in range(2, sum):
    if sum % i == 0:
        print("Not Prime")
        break
else:
    if sum < 2:
        print("Not Prime")
    else:
        print("Prime")'''

'''8.
 ATM Note Counter
A bank ATM dispenses ₹100 notes.
Write a program to:
- Read withdrawal amount
- Count how many ₹100 notes needed using loop
Input:
700
Output:
Notes = 7'''

'''n = int(input("Enter amount: "))

count = 0

while n >= 100:
    n -= 100
    count += 1

print("Notes =", count)'''


'''9.
 Bike Service Kilometer Checker
A bike needs service every 3000 km.
Write a program to:
- Read travelled kilometers
- Print every service checkpoint till entered km
Input:
10000
Output:
3000 6000 9000'''

'''n = int(input("Enter kilometers: "))

i = 3000

while i <= n:
    print(i, end=" ")
    i += 3000'''

'''0.
Lift Mode Operation – Advanced Smart Elevator System

A smart building elevator works in multiple intelligent modes based on the mode number entered by the control panel.  
The system must automatically execute floor movement instructions using loops.

Write a program:

- If mode = 1  
  Normal Up Mode activated.  
  Read current floor and destination floor.  
  Print all floors from current to destination in ascending order.

- Else if mode = 2  
  Down Mode activated.  
  Read current floor and destination floor.  
  Print all floors from current to destination in descending order.

- Else if mode = 3  
  Energy Saving Mode activated.  
  Read destination floor.  
  Lift starts from ground floor (0) and stops only on alternate floors till destination.

- Else  
  Emergency Mode activated.  
  Print "Emergency Alarm" 4 times using loop.

Input:
3
6

Output:
0 2 4 6
Input:
1
2
7
Output:
2 3 4 5 6 7
Input:
2
8
3
Output:
8 7 6 5 4 3
Input:
5
Output:
Emergency Alarm
Emergency Alarm
Emergency Alarm
Emergency Alarm'''

'''mode = int(input("Enter mode: "))

if mode == 1:
    current = int(input("Enter current floor: "))
    dest = int(input("Enter destination floor: "))

    i = current
    while i <= dest:
        print(i, end=" ")
        i += 1

elif mode == 2:
    current = int(input("Enter current floor: "))
    dest = int(input("Enter destination floor: "))

    i = current
    while i >= dest:
        print(i, end=" ")
        i -= 1

elif mode == 3:
    dest = int(input("Enter destination floor: "))

    i = 0
    while i <= dest:
        print(i, end=" ")
        i += 2

else:
    i = 1
    while i <= 4:
        print("Emergency Alarm")










