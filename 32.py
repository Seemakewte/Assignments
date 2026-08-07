'''1.
Mountain Hiking Elevation Analysis

Problem Statement

A trekking company records the elevation (in meters) reached by a hiker at different checkpoints during a mountain climb.

A checkpoint is considered a peak checkpoint if its elevation is not smaller than its adjacent checkpoints.

Given an array elevation[] of size N, find the index of any one peak checkpoint.

Test Case 1

Input:
elevation = [1200, 1450, 1700, 1600, 1500]

Output:
2

Explanation:
1700 is greater than both adjacent values 1450 and 1600.

Test Case 2

Input:
elevation = [800, 900, 950, 1000]

Output:
3

Explanation:
Last element can also be a peak because it has no right neighbor.

Test Case 3

Input:
elevation = [3000]

Output:
0

Explanation:
Single element is always a peak.
'''

'''
Mountain Hiking Elevation Analysis
Another Simple Way
'''


'''n = int(input("Enter size: "))
elevation = []

for i in range(n):
    x = int(input("Enter elevation: "))
    elevation.append(x)
peak = 0

for i in range(n):
    left = True
    right = True

    if i > 0 and elevation[i] < elevation[i - 1]:
        left = False
    if i < n - 1 and elevation[i] < elevation[i + 1]:
        right = False
    if left and right:
        peak = i
        break
print("Peak Index:", peak)'''


'''2.
Smart City Traffic Peak Load Analyzer

Problem Statement

A smart city monitors traffic density at different time intervals in a day.

An element is called a peak traffic point if it is greater than or equal to its adjacent elements.

You are given an array traffic[] of size N.

Tasks:

Find all peak elements
Calculate the sum of all peak traffic values
Find the product of all peak traffic values
Return the maximum peak value

Note:
If only one element exists, it is the only peak.

Test Case 1

Input:
traffic = [10, 50, 30, 70, 60, 90, 80]

Output:
Peaks = [50, 70, 90]
Sum = 210
Product = 315000
Max Peak = 90

Test Case 2

Input:
traffic = [100, 200, 150, 180, 170]

Output:
Peaks = [200, 180]
Sum = 380
Product = 36000
Max Peak = 200

Test Case 3

Input:
traffic = [5]

Output:
Peaks = [5]
Sum = 5
Product = 5
Max Peak = 5'''


''''num=int(input("Enter total number:"))
arr=[]
print("Entert the number one by one:")
for i in range(num):
	arr.append(int(input()))
print(arr)
peakElement=[]
sum=0
pro=1
for i in range(len(arr)):
	if i==0:
		if num==1 or arr[i] >= arr[i+1] :
			peakElement.append(arr[i])
			sum=sum+arr[i]
			pro=pro*arr[i]
	elif i==num-1:
		if arr[i] >= arr[i-1]:
			peakElement.append(arr[i])
			sum=sum+arr[i]
			pro=pro*arr[i]
	else:
		if arr[i] >= arr[i+1] and arr[i] >= arr[i-1]:
			peakElement.append(arr[i])	
			sum=sum+arr[i]
			pro=pro*arr[i]
print(peakElement)
print("Sum:",sum)
print("Product:",pro)
max=peakElement[0]
for i in range(1,len(peakElement)):
	if peakElement[i]>max:
		max=peakElement[i]
print("Max:",max)'''


'''3.Industrial Sensor Peak Energy Monitoring System

Problem Statement

A factory machine records energy consumption at regular intervals.

A peak is defined as a value greater than or equal to its neighbors.

Tasks:

Find all peak energy values
Compute sum of squares of peak values
Compute average of peak values
Return difference between max peak and min peak
If no peaks, return -1

Test Case 1

Input:
energy = [20, 40, 30, 60, 50]

Output:
Peaks = [40, 60]
Sum of squares = 5200
Average = 50
Difference = 20

Test Case 2

Input:
energy = [10, 20, 15, 25, 20, 30]

Output:
Peaks = [20, 25, 30]
Sum of squares = 1525
Average = 25
Difference = 10

Test Case 3

Input:
energy = [5]

Output:
Peaks = [5]
Sum of squares = 25
Average = 5
Difference = 0'''


'''n = int(input("Enter size: "))
arr = []

print("Enter elements one by one")
for i in range(n):
    arr.append(int(input()))

print("Energy =", arr)

peaks = []

for i in range(n):

    if n == 1:
        peaks.append(arr[i])

    elif i == 0:
        if arr[i] >= arr[i + 1]:
            peaks.append(arr[i])

    elif i == n - 1:
        if arr[i] >= arr[i - 1]:
            peaks.append(arr[i])

    else:
        if arr[i] >= arr[i - 1] and arr[i] >= arr[i + 1]:
            peaks.append(arr[i])

if len(peaks) == 0:
    print(-1)

else:
    sq_sum = 0

    for x in peaks:
        sq_sum += x * x

    avg = sum(peaks) / len(peaks)

    diff = max(peaks) - min(peaks)

    print("Peaks =", peaks)
    print("Sum of squares =", sq_sum)
    print("Average =", avg)
    print("Difference =", diff)'''


'''4.Problem: Sum of Leaders in an Array After Filtering Invalid Data (Python)

Definition
A company collects daily performance scores of employees. However, the dataset may contain invalid entries.

An element is called a leader if:

It is greater than all elements to its right side
The element must be valid, i.e., it should not be:
Negative number
Zero

Rightmost valid element is always considered a leader.

Input Format
First line → integer n
Second line → n space-separated integers

Output Format
Single integer → sum of all valid leader elements
If no valid elements exist → return -1

Rules
Before finding leaders:

Ignore all negative values and zeros
Work only on positive numbers
Then find leaders from the filtered sequence

Test Case 1

Input:
8
16 0 17 4 -3 3 5 2

Processing:
Filtered array:
[16, 17, 4, 3, 5, 2]

Leaders:
[17, 5, 2]

Output:
24

Test Case 2

Input:
6
-1 0 -5 0 -2 -3

Output:
-1

Test Case 3

Input:
5
10 20 30 40 50

Processing:
Filtered array:
[10, 20, 30, 40, 50]

Leaders:
[50]

Output:
50'''

'''n=int(input("Enter size: "))
arr=[]

print("Enter elements one by one")
for i in range(n):
    arr.append(int(input()))
print(arr)
valid=[]
for i in arr:
    if i>0:
        valid.append(i)

if len(valid)==0:
    print(-1)
else:
    leaders=[]
    max_right=0

    for i in range(len(valid)-1,-1,-1):
        if valid[i]>max_right:
            leaders.append(valid[i])
            max_right=valid[i]

    leaders.reverse()

    s=0
    for i in leaders:
        s+=i

    print("Filtered Array =",valid)
    print("Leaders =",leaders)
    print("Sum =",s)'''




























