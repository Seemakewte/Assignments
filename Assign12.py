'''1. Product of Odd Numbers up to N

A puzzle game rewards players by multiplying odd numbers up to n.
Write a program using loops to find product of odd numbers.

Input:
5

Output:
15'''


'''n = int(input("Enter num: "))
product = 1

for n in range(1,n+1):
    if n%2 != 0 :
        product = product*n
print("product",product)'''    


'''2. Count Numbers Divisible by 7 Between Two Numbers

A company filters lucky coupon numbers divisible by 7.
Write a program using loops to count such numbers in range.

Input:
1 30

Output:
Count = 4'''
 
'''n1 = int(input("Enter num1: "))
n2 = int(input("Enter num2: "))
sum = 0
count =0
for i in range(n1,n2 + 1) :
    if i%7==0:
        count+=1
        sum=sum+(n1+n2)
print("count:",count)'''

'''3. Display Numbers Ending with 5

A supermarket tracks token numbers ending in 5.
Write a program using loops to display numbers ending with 5 between two numbers.

Input:
10 40

Output:
15 25 35'''

'''n1 = int(input("Enter num1: "))
n2 = int(input("Enter num2: "))
count = 0

for i in range(n1,n2+1) :
    if i % 10 == 5 :
        print(i,end=" ")'''


'''4. Strong Number Checker

A digital lock opens only for strong numbers.

A strong number is a number whose sum of factorial of digits equals the number.

Example:
145 = 1! + 4! + 5!

Write a program using loops to check strong number.

Input:
145

Output:
Strong Number'''

'''n = int(input ("Enter number: "))
sum = 0
for digit in str(n) :
    digit = int(digit)
    f = 1
    for i in range(1,digit+1):
        f *= i
    sum += f 
if sum == n:
    num = "Strong Number" 
else:
    num = "Not Strong Number"
    
print("output:",num)'''


'''5. Harshad Number Checker
A number scanner is installed in a research laboratory where thousands of numeric access codes are tested every day. To identify mathematically balanced codes, the system checks whether the entered number qualifies as a Harshad number. Numbers passing this test are considered valid for the next stage of processing.

A Harshad number is a number that is exactly divisible by the sum of its digits.

Example:
18 → 1 + 8 = 9 and 18 ÷ 9 = 2

Write a program using loops to check whether the entered number is a Harshad number.

Input:
18

Output:
Harshad Number'''

'''n = int(input("Enter number: "))
temp = n
sum = 0

while temp>0:
    digit = temp % 10 
    sum += digit
    temp = temp//10

if n % sum == 0 :
    print("Harshad Number")
else:
    print("Not Harshad Number")'''
    
    

'''6. Automorphic Number Checker

A digital security company designs smart lockers that open only for special self-matching numeric codes. When a user enters a number, the system squares the number and checks whether the result ends with the same digits as the original code. If yes, the locker grants access.

An automorphic number is a number whose square ends with the same number.

Example:
25² = 625

Write a program using loops to check whether the entered number is an Automorphic number.

Input:
25

Output:
Automorphic Number'''


'''n = int(input("enter number: "))
sq = n*n
temp_n = n
temp_sq = sq 

is_automorphic = True

while temp_n > 0:
    if temp_n % 10 != temp_sq % 10:
        is_automorphic = False
        break
    temp_n = temp_n // 10
    temp_sq = temp_sq // 10

if is_automorphic:
    print("Automorphic Number")
else:
    print("Not Automorphic Number")'''


'''7. Duck Number Checker

A verification system is used by an e-commerce company to validate promotional coupon numbers. Coupon numbers containing at least one zero in between digits are considered special duck numbers. However, if the number starts with zero, it is rejected immediately.

A duck number is a number that contains at least one zero but does not start with zero.

Example:
1023

Write a program using loops to check whether the entered number is a Duck number.

Input:
1023

Output:
Duck Number'''

'''n = int(input("Enter number: "))

temp = n
has_zero = False

while temp > 0:
    digit = temp % 10
    if digit == 0:
        has_zero = True
        break
    temp = temp // 10

if has_zero:
    print("Duck Number")
else:
    print("Not Duck Number")'''


'''8.Mirror Difference Transaction Verification System
A multinational banking company processes thousands of daily transaction IDs. To detect suspicious patterns and validate system-generated IDs,
 the security software performs a Mirror Difference Verification Test.
For every entered transaction ID:

Reverse the digits of the transaction ID

Find the absolute difference between the original ID and the reversed ID


Count the total number of digits in the difference


Apply the following conditions using if-elif-else:

If the difference is 0, print Perfect Match


Else if the difference is divisible by 9, print Verified


Else print Rejected


Write a program to automate this verification process using loops and conditional statements.
Input:
4215
Output:
Reverse = 5124Difference = 909Digits = 3Verified
Input:
1221
Output:
Reverse = 1221Difference = 0Digits = 1Perfect Match
Input:
1234
Output:
Reverse = 4321Difference = 3087Digits = 4Verified'''


'''n = int(input("Enter transaction ID: "))

temp = n
rev = 0

while temp > 0:
    rev = rev * 10 + (temp % 10)
    temp //= 10

diff = abs(n - rev)

count = 0
temp = diff

while temp > 0:
    count += 1
    temp //= 10
else:
    if diff == 0:
        count = 1

print("Reverse =", rev)
print("Difference =", diff)
print("Digits =", count)

if diff == 0:
    print("Perfect Match")
elif diff % 9 == 0:
    print("Verified")
else:
    print("Rejected")'''



'''9.Step Difference Number Analyzer
A mathematics research center studies hidden patterns inside numbers.
For every entered number, the system compares adjacent digits step by step.

Write a program to:

Find the absolute difference between every pair of adjacent digits
Display all step differences
Find the sum of all step differences
Find the largest step difference
If the sum of step differences is divisible by the number of digits, print Balanced Number
Otherwise print Unbalanced Number

Use loops wherever required.

Input:
57294
Output:
Step Differences: 2 5 7 5
Sum = 19
Largest = 7
Unbalanced Number'''



'''n = int(input("Enter number: "))

temp = n
digits = 0

while temp > 0:
    digits += 1
    temp //= 10

temp = n
prev = temp % 10
temp //= 10

sum_diff = 0
max_diff = 0

diffs = []

while temp > 0:
    curr = temp % 10
    diff = prev - curr
    
    if diff < 0:
        diff = -diff
    
    diffs.append(diff)
    
    sum_diff += diff
    
    if diff > max_diff:
        max_diff = diff
    
    prev = curr
    temp //= 10

diffs.reverse()

print("Step Differences:", *diffs)
print("Sum =", sum_diff)
print("Largest =", max_diff)

if sum_diff % digits == 0:
    print("Balanced Number")
else:
    print("Unbalanced Number")'''





























