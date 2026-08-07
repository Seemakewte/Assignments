'''1.
Email Username Validator
A company wants to check whether an employee email username is valid before creating an official account.
Conditions:
- Username should start with a letter
- Username can contain letters, digits, underscore (_)
- No spaces allowed
- Length should be between 5 and 12 characters

Input:
Enter username: ajay_123

Output:
Valid Username'''

'''s = input("Enter username: ")

flag = 1
length = len(s)
first = s[0]

if not ((first >= 'a' and first <= 'z') or
        (first >= 'A' and first <= 'Z')):
    flag = 0
for ch in s:
    if ch == " ":
        flag = 0
    elif not (
        (ch >= 'a' and ch <= 'z') or
        (ch >= 'A' and ch <= 'Z') or
        (ch >= '0' and ch <= '9') or
        ch == "_"):
        flag = 0
if length < 5 or length > 12:
    flag = 0
if flag == 1:
    print("Valid Username")
else:
    print("Invalid Username")'''


'''2.Mobile Number Digit Counter

A telecom company wants to count how many digits are present in a customer contact number entered with spaces or symbols.

Input:
Enter contact number: +91 98765-43210

Output:
Total digits: 12'''

'''s=input("Enter contact number: ")
count=0

for ch in s:
    if ch>='0' and ch<='9':
        count+=1
print("Total digit:",count)'''



'''3.Word Counter in Complaint Message

A customer care system wants to count how many words are present in a complaint message.

Input:
Enter complaint: Delivery was delayed again today

Output:
Total words: 5'''


'''s=input("Enter Complaint: ")
count=0

for ch in s:
    if ch == " ":
        count+=1
words=count+1
print("Total words:",words)'''



'''4.Employee ID Validator

A company wants to validate employee IDs before storing them in the database.

Conditions:
- ID must start with "EMP"
- Total length should be 8
- Remaining characters should be digits only

Input:
Enter Employee ID: EMP10234

Output:
Valid Employee ID'''


'''s=input("Enter Employee ID: ")
flag=1 #use for check the cond is ture or not

if len(s)!=8:
    flag=0

elif s[0] != 'E' or s[1] != 'M' or s[2] !='P':
    flag=0
else:
    for ch in s[3]:
        if not (ch>='0' and ch<='9'):
            flag=0

if flag == 1:
    print("Valid Employee ID")
else:
    print("Invalid Employee ID")'''


'''5.Palindrome Product Code Checker

A factory wants to identify whether a product code reads the same forward and backward.

Input:
Enter product code: MADAM

Output:
Palindrome Code

Input:
Enter product code: PRODUCT

Output:
Not a Palindrome Code'''

'''s = input("Enter product code: ")
rev = ""

for ch in s[::-1]:
    rev = rev+ch

if s==rev:
    print("Palindrome Code")
else:
    print("Not a Palindrome Code")'''


'''6.Product Code Verification System

An e-commerce company wants to verify whether two product codes are rearranged versions of each other.
Conditions:
- Ignore spaces
- Ignore case sensitivity

Input:
Enter first product code: Dormitory
Enter second product code: Dirty Room

Output:
Both Product Codes are Matching'''

code1 = input("Enter first product code: ")
code2 = input("Enter second product code: ")

new1 = ""
new2 = ""

# Remove spaces from first string
for ch in code1:
    if ch != " ":
        new1 += ch.lower()

# Remove spaces from second string
for ch in code2:
    if ch != " ":
        new2 += ch.lower()

# Sort and compare
if sorted(new1) == sorted(new2):
    print("Both Product Codes are Matching")
else:
    print("Both Product Codes are Not Matching")


'''7.Smart City Citizen Information Formatter
The Smart City Management Department is developing a digital portal to store citizen information in a professional format. Many citizens enter their details using small letters, uppercase letters, mixed casing, or numbers, which creates problems while generating official documents like ID cards, electricity bills, tax records, certificates, and address proofs.

To solve this issue, the department wants a program that automatically converts only the first character of every word into uppercase while keeping the remaining characters unchanged.

The input may contain:
- Words already written in uppercase
- Mixed-case words
- Numbers
- Address details
- Department names
- City names

Task:
Read a complete string from the user and convert the first character of every word into uppercase.

Conditions:
- Words may contain spaces between them
- Do not use built-in title() function
- Digits should remain unchanged

Input:
Enter citizen information:
deepika padukone from smart city raisen madhya pradesh

Output:
Formatted Information:
Deepika Padukone From Smart City Raisen Madhya Pradesh


Test Case 2:
Input:
Enter citizen information:
DEEPIKA pADukone ward number 12

Output:
Formatted Information:
DEEPIKA PADukone Ward Number 12


Test Case 3:
Input:
Enter citizen information:
government engineering college bhopal zone 3

Output:
Formatted Information:
Government Engineering College Bhopal Zone 3


Test Case 4:
Input:
Enter citizen information:
python FULL stack developer batch 18

Output:
Formatted Information:
Python FULL Stack Developer Batch 18'''


'''s=input("Enter citizen information: ")
result=" "
i=0
while i<len(s):
    ch=s[i]
    if i==0 or s[i-1]==" ":
        if ch >= 'a' and ch<='z':
            ch=chr(ord(ch)-32)
    result = result + ch
    i+=1
print("Formatted Information:",result)'''


'''8.Airport Passenger Name Formatting System

An international airport is developing an automated passenger management system. Many passengers enter their details in different formats such as lowercase, uppercase, mixed-case letters, and numbers while booking flight tickets online.

Due to inconsistent formatting, problems occur while generating boarding passes, security verification records, and passenger identity reports.

To solve this issue, the airport authority wants a program that automatically converts only the first character of every word into uppercase while keeping all remaining characters unchanged.

The input may contain:
- Passenger names
- Passport details
- Terminal names
- Seat numbers
- City names
- Mixed uppercase/lowercase letters
- Digits

Task:
Read a complete string from the user and convert the first character of every word into uppercase.

Conditions:
- Words may contain spaces
- Digits should remain unchanged
- Do not use built-in title() function

Input:
Enter passenger details:
deepika padukone flight ai202 terminal 3 mumbai

Output:
Formatted Details:
Deepika Padukone Flight Ai202 Terminal 3 Mumbai

Test Case 2:
Input:
Enter passenger details:
DEEPIKA pADukone gate number 12

Output:
Formatted Details:
DEEPIKA PADukone Gate Number 12


Test Case 3:
Input:
Enter passenger details:
international departure terminal delhi airport
Output:
Formatted Details:
International Departure Terminal Delhi Airport


Test Case 4:
Input:
Enter passenger details:
business class passenger seat b12

Output:
Formatted Details:
Business Class Passenger Seat B12'''

'''s=input("Enter passenger details: ")
result=" "
i=0
while i<len(s):
    ch=s[i]
    if i==0 or s[i-1]==" ":
        if ch >= 'a' and ch<='z':
            ch=chr(ord(ch)-32)
    result = result + ch
    i+=1
print("Formatted Details:",result)'''



















    






























