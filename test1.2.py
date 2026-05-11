'''1.Digit Frequency Balance Analyzer

A data security system analyzes numeric IDs to check digit distribution patterns.

For a given number, the system evaluates how frequently each digit appears.

Write a program to:

Count how many times each digit appears in the number
Display only the digits that appear more than once
Find the total count of repeated digits
Find the digit with maximum frequency
If no digit repeats, print Unique Number
If at least one digit repeats, print Repeated Pattern Detected

Use loops wherever required.

Input:
1223451

Output:
Repeated Digits: 1 2
Total Repeated Count = 4
Max Frequency Digit = 1
Repeated Pattern Detected'''



'''n = int(input("Enter number: "))
temp = n

repeated_total = 0
max_count = 0
max_digit = -1

print("Repeated Digits:", end=" ")

while temp > 0:
    digit = temp % 10
    temp = temp // 10

    
    check = n
    already_done = False

    while check > 0:
        d = check % 10
        check = check // 10

        if d == digit:
            break
        if check % 10 == digit:
            already_done = True

    if already_done:
        continue

   
    count = 0
    num = n

    while num > 0:
        d = num % 10
        if d == digit:
            count += 1
        num = num // 10

    if count > 1:
        print(digit, end=" ")
        repeated_total += count

    
    if count > max_count:
        max_count = count
        max_digit = digit


if repeated_total == 0:
    print("\nUnique Number")
else:
    print("\nTotal Repeated Count =", repeated_total)
    print("Max Frequency Digit =", max_digit)
    print("Repeated Pattern Detected")'''




'''2.
Digit Threshold Break Analyzer

A monitoring system analyzes numeric IDs to detect high-value digits. 
The system keeps adding digits one by one, but stops processing as soon as the running sum exceeds a given threshold.

Write a program to:

Accept a number and a threshold value
Traverse digits from right to left
Keep adding digits to a running sum
Display each digit added
The moment sum exceeds the threshold, stop using break
Display:
- Digits processed
- Final sum
- Count of digits processed
If threshold is never exceeded, print Threshold Not Reached

Use loops and break wherever required.

Input:
57294
Threshold = 10

Output:
Digits Processed: 4 9
Sum = 13
Count = 2
Threshold Exceeded

Input:
1234
Threshold = 15

Output:
Digits Processed: 4 3 2 1
Sum = 10
Count = 4
Threshold Not Reached'''

n=int(input("enter no: "))
t=int(input("enter no: "))
sum=0
count=0
threshold=0
print("digits processed = ",end=" ")
while n>0:
    rem=n%10
    print(rem,end=" ")
    sum=sum+rem
    count += 1
    n=n//10
    if sum>t:
        threshold = 1
        break
print()
print("sum=",sum)
print("count=",count)
if sum> threshold:
    print("threshold exceeded")
else:
    print("threshold not reached")
































