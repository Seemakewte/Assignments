'''1.Digit Product Analyzer System

A data analytics company studies patterns in numeric transaction IDs to detect hidden behaviors.

For every entered number, the system analyzes relationships between its digits.

Write a program to:

Find the product of every pair of adjacent digits
Display all the products
Find the sum of all these products
Find the smallest product value
If the sum of products is divisible by the total number of digits, print Stable Number
Otherwise print Unstable Number

Use loops wherever required.

Input:
57294

Output:
Products: 35 14 18 36
Sum = 103
Smallest = 14
Unstable Number'''

'''n = input("Enter number: ")

products = []
sum_prod = 0

for i in range(len(n)-1):
    prod = int(n[i]) * int(n[i+1])
    products.append(prod)
    sum_prod += prod

smallest = min(products)

print("Products:", *products)
print("Sum =", sum_prod)
print("Smallest =", smallest)

if sum_prod % len(n) == 0:
    print("Stable Number")
else:
    print("Unstable Number")'''


'''2.
Digit Order Break Analyzer

A number validation system checks whether digits of an ID follow a strict increasing pattern. The moment the pattern breaks, the system stops further checking.

Write a program to:

Traverse the digits from left to right
Check whether each digit is greater than the previous digit
If the pattern breaks at any point, stop checking further using break
Display the position where the order breaks (1-based index)
If no break occurs, print Strictly Increasing Number

Use loops and break wherever required.

Input:
12357

Output:
Strictly Increasing Number

Input:
12342

Output:
Break at position = 4
Not Increasing Number'''

'''n = input("Enter number: ")

flag = 0

for i in range(1, len(n)):
    if n[i] <= n[i-1]:
        print("Break at position =", i)
        print("Not Increasing Number")
        flag = 1
        break

if flag == 0:
    print("Strictly Increasing Number")'''

'''3.
Zero Detection & Early Termination System

A financial system scans transaction IDs digit by digit. If a digit '0' is found, the system immediately stops processing further digits for security reasons.

Write a program to:

Traverse each digit of the number from right to left
Display each digit processed before encountering 0
Stop the loop immediately when 0 is found using break
Count how many digits were processed before termination
If no zero is found, print No Zero Found

Use loops and break wherever required.

Input:
572049

Output:
Digits Processed: 9 4
Count = 2
Zero Found - Process Stopped

Input:
56789

Output:
Digits Processed: 9 8 7 6 5
Count = 5
No Zero Found'''

'''n = int(input("Enter number: "))
count = 0
temp = n

print("Digits Processed:", end=" ")

while temp > 0:
    digit = temp % 10

    if digit == 0:
        print()
        print("Count =", count)
        print("Zero Found - Process Stopped")
        break

    print(digit, end=" ")
    count += 1
    temp //= 10

else:
    print()
    print("Count =", count)
    print("No Zero Found")'''

'''4. Digit Gap Consistency Checker

A number analysis system checks whether the gap between digits follows a consistent pattern.

Write a program to:

Find the absolute difference between first two digits
Compare this difference with all next adjacent digit differences
If any difference is not equal to the first difference, stop using break
Display:
- Initial gap
- Whether all gaps are same or not

Input:
8642

Output:
Initial Gap = 2
Consistent Pattern

Input:
97531

Output:
Initial Gap = 2
Consistent Pattern

Input:
5321

Output:
Initial Gap = 2
Pattern Break Detected'''



'''n = int(input("Enter number: "))

temp = n
rev = 0

while temp > 0:
    rev = rev * 10 + temp % 10
    temp //= 10

prev = rev % 10
rev //= 10

curr = rev % 10
initial_gap = abs(prev - curr)

print("Initial Gap =", initial_gap)

prev = curr
rev //= 10

flag = 0

while rev > 0:
    curr = rev % 10
    gap = abs(prev - curr)

    if gap != initial_gap:
        print("Pattern Break Detected")
        flag = 1
        break

    prev = curr
    rev //= 10

if flag == 0:
    print("Consistent Pattern")'''


'''5. Digit Alternating Sum System

A coding system calculates alternating sum of digits (add, subtract, add...).

Write a program to:

Traverse digits from left to right
Add first digit, subtract second, add third, and so on
Display final alternating sum
If result is positive → print Positive Pattern
Else → print Negative Pattern

Input:
1234

Output:
Result = -2
Negative Pattern

Input:
8642

Output:
Result = 8
Positive Pattern'''

n = int(input("Enter number: "))

temp = n
rev = 0

while temp > 0:
    rev = rev * 10 + temp % 10
    temp //= 10

result = 0
sign = 1

while rev > 0:
    digit = rev % 10
    result += sign * digit
    sign *= -1
    rev //= 10

print("Result =", result)

if result > 0:
    print("Positive Pattern")
else:
    print("Negative Pattern")


















