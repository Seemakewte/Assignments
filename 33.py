'''NOTE: In all programs, read the length and list elements from the user.

====================================================================

1. First Non-Repeating Number
   ====================================================================

Scenario

An online voting system stores vote IDs in a list.

Find the first vote ID that appears only once.

Requirements

* Read N and list elements from user
* Find the first non-repeating number
* If no such number exists, display an appropriate message

Test Case 1

Input:
[4, 5, 1, 2, 1, 2, 4]

Output:
First Non-Repeating Number = 5

Test Case 2

Input:
[7, 7, 8, 8]

Output:
No Non-Repeating Number Found'''


'''n=int(input("enter size"))
arr=[]
print("enter element one by one")
for i in range(n):
    arr.append(int(input()))
print(arr)

for i in arr:
    count=0
    for j in arr:
        if i==j:
            count+=1
    if count==1:
        print("fiirst non repeating number: ",i)
        break
else:
    print("NO None Number Found")'''
            

'''2. First Repeating Number
Scenario

A security system logs employee IDs.

Find the first ID that repeats in the list.

Requirements

* Read N and list elements from user
* Find the first repeating number
* If no repeating number exists, display an appropriate message

Test Case 1

Input:
[10, 5, 3, 4, 3, 5]

Output:
First Repeating Number = 3

Test Case 2

Input:
[1, 2, 3, 4]

Output:
No Repeating Number Found'''


'''n=int(input("enter size"))
arr=[]
print("enter element one by one")
for i in range(n):
    arr.append(int(input()))
print(arr)

seen=[]
found=False
for i in arr:
    if i in seen:
        print("First Repeating Number:",i)
        found=True
        break
    else:
        seen.append(i)
if found==False:
    print("No Repeating Number Found")'''


'''3. Missing Number Detector
Scenario

Numbers from 1 to N should exist in a sequence, but one number is missing.

Requirements

* Read N and list elements from user
* Find the missing number
* Assume numbers belong to the range 1 to N+1

Test Case 1

Input:
[1, 2, 3, 5]

Output:
Missing Number = 4

Test Case 2

Input:
[2, 3, 4, 5]

Output:
Missing Number = 1

Test Case 3

Input:
[1, 2, 4, 5]

Output:
Missing Number = 3'''

'''n=int(input("enter size"))
arr=[]
print("enter element one by one")
for i in range(n):
    arr.append(int(input()))
print(arr)


for i in range(1,n+2):
    if i not in arr:
        print("Missing Number :",i)
        break'''


'''4. Longest Consecutive Sequence
Scenario

Find the longest sequence of consecutive numbers present in the list.

Requirements

* Read N and list elements from user
* Find the length of the longest consecutive sequence
* Display the sequence length

Test Case 1

Input:
[100, 4, 200, 1, 3, 2]

Output:
Longest Consecutive Length = 4

Explanation:
Sequence = 1, 2, 3, 4

Test Case 2

Input:
[10, 11, 12, 20]

Output:
Longest Consecutive Length = 3'''

'''n = int(input("Enter size: "))
arr = []
for i in range(n):
    arr.append(int(input()))
arr.sort()

count = 1
maxlen = 1

for i in range(1, n):
    if arr[i] == arr[i-1] + 1:
        count += 1
    else:
        count = 1
    if count > maxlen:
        maxlen = count

print("Longest Consecutive Length =", maxlen)'''

'''5. Equilibrium Index Finder
===========================

Scenario

Find an index where:

# Sum of elements on the left side

Sum of elements on the right side

Requirements

* Read N and list elements from user
* Find equilibrium index
* If not found, display message

Test Case 1

Input:
[1, 3, 5, 2, 2]

Output:
Equilibrium Index = 2

Explanation:
1 + 3 = 2 + 2

Test Case 2

Input:
[1, 2, 3]

Output:
No Equilibrium Index Found'''















































