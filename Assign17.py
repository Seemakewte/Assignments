'''1. Adjacent Digit Difference Analyzer

A system analyzes differences between consecutive digits in a number.

Write a program to:

Find the difference between every pair of adjacent digits
Display all differences
Count how many differences are even
Find the largest difference
If all differences are same → print Uniform Difference
Else → print Non-Uniform Pattern

Input:
84261

Output:
Differences: 4 2 4 5
Even Differences Count = 3
Max Difference = 5
Non-Uniform Pattern''' 

'''n = input("Enter Number: ")

even_count = 0
max_diff = 0
first_diff = None
uniform = True

print("diff: ",end = " ")
for i in range(len(n)-1):
    diff = abs(int(n[i+1]) - int(n[i]))
    print(diff,end = " ")

    if diff%2==0:
        even_count+=1
    
    if diff>max_diff:
        max_diff = diff
 
    if first_diff is None:
        first_diff = diff
    elif diff != first_diff:
        uniform = False

print()
print("Even Differences Count =", even_count)
print("Max Difference =", max_diff)

if uniform:
    print("Uniform Difference")
else:
    print("Non-Uniform Pattern")'''



'''2. Digit Sum Mirror Checker

A validation system checks symmetry in digit sums.

Write a program to:

Split number into two halves
Find sum of first half digits
Find sum of second half digits
Display both sums
If both sums are equal → print Balanced Number
Else → print Unbalanced Number

Input:
123321

Output:
First Half Sum = 6
Second Half Sum = 6
Balanced Number'''


'''n = input("enter no.: ")

length = len(n)
half = length // 2

first_sum=0
second_sum=0

for i in range(half):
    first_sum += int(n[i])

for i in range(half,length):
    second_sum += int(n[i])

print("First Half Sum =", first_sum)
print("Second Half Sum =", second_sum)

if first_sum == second_sum:
    print("Balanced Number")
else:
    print("Unbalanced Number")'''


'''3.Digit Neighbor Sum Analyzer

A system analyzes the relationship between a digit and its immediate neighbors.

Write a program to:

Traverse digits from left to right (ignore first and last digit)
For each digit, calculate sum of its adjacent digits
Check if current digit is equal to the sum of its neighbors
Display such digits
Count how many such digits exist
If none found → print No Matching Digit
Else → print Neighbor Sum Pattern Found

Input:
121314

Output:
Matching Digits: 2 3
Count = 2
Neighbor Sum Pattern Found'''



'''n = input("Enter Number: ")
count = 0

print("Matching Digits:", end=" ")

for i in range(1, len(n)-1):   
    left = int(n[i-1])
    curr = int(n[i])
    right = int(n[i+1])
    
    if curr == left + right:
        print(curr, end=" ")
        count += 1

print()
print("Count =", count)

if count == 0:
    print("No Matching Digit")
else:
    print("Neighbor Sum Pattern Found")'''


'''4.Digit Gap Analyzer

A system analyzes the gap between consecutive digits.

Write a program to:

Traverse digits from left to right
Find the absolute difference between current digit and next digit
Display each difference
Count how many differences are greater than 2
Find the maximum difference
If all differences ≤ 2 → print Smooth Number
Else → print Irregular Pattern

Input:
86421

Output:
Differences: 2 2 2 1
Count (>2) = 0
Max Difference = 2
Smooth Number'''
 

'''n = input("Enter number: ")
count = 0
max_diff = 0
smooth = True
print("Diff:",end =" ")

for i in range(len(n)-1):
    diff = abs(int(n[i])-int(n[i+1]))
    print(diff,end=" ")
   

    if diff>2:
        count+=1
        smooth =  false

    if diff>max_diff:
        max_diff = diff

print()
print("Count(>2):",count)
print("Max Diff=",max_diff)

if smooth:
    print("Smooth Number")
else:
    print("Irregular Pattern")'''


'''5.Tech Number Checker

A number is called a Tech Number if:

It has even number of digits
Split it into two equal halves
Add both halves
Square the sum
If result equals original number → Tech Number

Write a program to:

Count digits
If digits are even, split the number
Find sum of both halves
Square the sum
Display intermediate values
Check and print result

Input:
2025

Output:
First Half = 20
Second Half = 25
Sum = 45
Square = 2025
Tech Number'''

'''n = input("enter no.: ")

length = len(n)

if length % 2==0:
    half = length//2

    first = int(n[:half])
    second = int(n[half:])
    
    print("First Half =", first)
    print("Second Half =", second)
    
    total = first + second
    print("Sum =", total)
    
    square = total * total
    print("Square =", square)
    
    if square == int(n):
        print("Tech Number")
    else:
        print("Not a Tech Number")
else:
    print("Not a Tech Number (Odd digits)")''' 
    










      