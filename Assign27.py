'''1. Remove All Special Characters from a String

Online Banking Customer Data Cleaning System

A private bank has launched a new online account opening portal. While entering customer details, many users accidentally type unnecessary symbols, emojis, hashtags, dollar signs, and special characters in their names and addresses.

Before storing the data into the database, the bank wants a Python program that removes all unwanted special characters and keeps only:

* Alphabets
* Numbers
* Spaces

The cleaned value should be stored back into the original string variable.

Input:

Deepika@@ Padukone!! 123
Output:
Deepika Padukone 123
Input:
Ajay###Singh$$$
Output:
AjaySingh'''

'''s=input("enter string")
result=""
for ch in s:
    if ch.isalpha() or ch==" ":
        result+=ch
s=result
print(s)'''

'''s = input("Enter text: ")
result = ""
for ch in s:
    if ch >= 'A' and ch <= 'Z':
        result = result + ch
    elif ch >= 'a' and ch <= 'z':
        result = result + ch
    elif ch >= '0' and ch <= '9':
        result = result + ch
    elif ch == ' ':
        result = result + ch
s = result
print(s)'''


'''2. Reverse Sentence + Reverse Each Word
Secret Military Communication Decoder
A defense organization stores highly confidential messages in encrypted form.
To decode the message:

1. Reverse the entire sentence.
2. Reverse every individual word.
3. Store the final result back into the original string variable.

You must use the split() method.
Input:

```
Python is powerful
```
Output:

```
lufrewop si nohtyP
```'''
'''s=input("enter string: ")
words=s.split()
result=""
i=len(words)-1
while i>=0:
    word=words[i]
    rev=""
    j=len(word)-1
    while j>=0:
        rev=rev+word[j]
        j-=1
    print(rev,end=" ")
    i-=1
    
s = result
print(s)''' 
    


'''3. Find the First Non-Repeated Character

Railway Ticket Fraud Detection System

The railway department generates ticket reference IDs automatically.

Sometimes, due to technical issues, many characters get repeated inside the ticket ID.

The department wants a Python program that finds the first character that appears only once in the string.

Example 1

Input:
aabbccddefg
Output:

```
e
```'''
'''s=input("Enter string: ")
i=0
while i < len(s):
    count = 0
    j = 0
    while j < len(s):
        if s[i] == s[j]:
            count = count + 1
        j = j + 1
    if count == 1:
        print(s[i])
        break
    i = i + 1'''


'''4. Program should work for both uppercase and lowercase letters.

 Find the Shortest Word in a Sentence

Telecom SMS Cost Optimization System

A telecom company charges customers based on the length of words used in bulk SMS campaigns.

The company wants to identify the shortest word in every message for analytics purposes.

Write a Python program to find the shortest word from a given sentence.

Input:

```
Python is very easy to learn
```

Output:

```
is
```'''
'''s=input("enter string: ")
words=s.split()
short=words[0]
i=1
while i<len(words):
    if len(words[i])<len(short):
        short=words[i]
    i+=1
print("shortest word:",short)'''  


'''5. Find the Number of Unique Characters in a String
Password Strength Analyzer
A cybersecurity company checks password strength based on the number of unique characters present.

Passwords containing more unique characters are considered more secure.
Write a Python program to count the number of unique characters in a string.
Input:
```
aabbccdde
``
Output:
```
5
```'''
'''s = input("Enter String: ")

unique = ""

for i in s:

    if i not in unique:
        unique += i

print(len(unique))'''

'''6. Find Occurrence of a Word in a String

Product Review Analysis System

An e-commerce company wants to analyze customer reviews.

The company wants a Python program to count how many times a particular word appears in a review.

Input Sentence:

```
iphone is good and iphone battery is strong
```

Word:

```
iphone
```

Output:

```
2
``
---'''
'''s = input("Enter Sentence: ")

word = input("Enter Word: ")

arr = s.split()

count = 0

for i in arr:

    if i == word:
        count += 1

print(count)'''

'''7. Remove Duplicate Words from a String

Voice Assistant Noise Correction System

A voice assistant records spoken commands from users.

Due to microphone disturbance and network lag, some words are repeated multiple times.

The company wants a Python program that removes duplicate words while maintaining the original order.

``
hello hello how are are you
```

Output:

```
hello how are you
```'''
'''s = input("Enter String: ")

words = s.split()

result = []

for i in words:

    if i not in result:
        result.append(i)

for i in result:
    print(i, end=" ")'''


'''8.
Find the Second Highest Repeating Character in a String

Social Media Trend Analysis System

A social media company analyzes hashtags and user comments to identify trending character patterns.

The analytics team wants a Python program to find the character with the second highest frequency in a given string.

This helps detect secondary trending patterns in user activity.

Input:

aaabbbbccddeee

Output:

e

Explanation:

b occurs 4 times → highest
e occurs 3 times → second highest

Condition:

Program should work for both uppercase and lowercase letters.
Spaces should be ignored.
If no second highest frequency exists, print:
Second highest repeating character not found'''

s = input("Enter string: ")

freq = {}

i = 0

while i < len(s):

    ch = s[i]

    if ch != " ":

        if ch in freq:
            freq[ch] += 1
        else:
            freq[ch] = 1

    i += 1

highest = 0
second = 0
high_char = ""
second_char = ""

for k in freq:

    if freq[k] > highest:

        second = highest
        second_char = high_char

        highest = freq[k]
        high_char = k

    elif freq[k] > second and freq[k] != highest:

        second = freq[k]
        second_char = k

if second_char == "":
    print("Second highest repeating character not found")

else:
    print(second_char)