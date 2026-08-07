#RECURSION ASSIGNMNET QUESTION:

'''Assignment 1: Smart Street Lights (Fibonacci Series)

A smart city installs street lights in a newly developed area. The number of lights installed each month follows the Fibonacci pattern.

Month 1 → 0 lights
Month 2 → 1 light
Every following month, the number of lights installed is the sum of the previous two months.

As a software developer, your task is to help the city planning department generate the installation schedule.

Task

Write a recursive function to print the first N Fibonacci numbers.

Input
Enter the number of months:
7
Output
0 1 1 2 3 5 8 '''


'''def fibno(n):
    if n==0:
        return 0
    elif n==1:
        return 1
    else:
        return fibno(n-1) + fibno(n-2)

n=int(input("enter the number of months: "))


for i in range(n):
    print(fibno(i),end=" ")'''
       

'''Assignment 2: Binary Converter for Embedded System

An embedded systems company develops microcontrollers that understand only binary values. Engineers enter decimal numbers, and the software must convert them into binary before sending them to the device.

As a software developer, write a recursive program to perform this conversion.

Task

Write a recursive function to convert a decimal number into its binary representation.

Input
Enter a decimal number:
25
Output
Binary Number = 11001

Note: Do not use Python's built-in bin() function.'''



'''def binary(n):
    if n > 1:
        binary(n // 2)
    print(n % 2, end="")

num = int(input("enter a decimal number: "))
print("Binary Number =", end=" ")
binary(num)'''


'''Assignment 3: Security PIN Verification (Palindrome Number)

A bank allows customers to choose a special PIN. For promotional purposes, the bank rewards customers whose PIN is a palindrome (reads the same from left to right and right to left).

As a software developer, write a recursive program to verify whether the entered PIN is a palindrome.

Task

Write a recursive function to reverse the given number and determine whether it is a palindrome.

Input 1
Enter PIN:
1221
Output 1
Palindrome Number
Input 2
Enter PIN:
1234
Output 2
Not a Palindrome Number'''



'''def reverse(n, rev):
    if n == 0:
        return rev
    return reverse(n // 10, rev * 10 + (n % 10))

num = int(input("enter PIN: "))

reversed_num = reverse(num, 0)

if num == reversed_num:
    print("Palindrome Number")
else:
    print("Not a Palindrome Number")'''



'''Assignment 4:
 Lottery Ticket Verification (Count Occurrences Using Recursion)

A lottery company assigns a unique ticket number to every participant. Before announcing the results, the company wants to determine how many times a lucky digit appears in a ticket number. This helps identify tickets eligible for special bonus rewards.

As a software developer, your task is to write a recursive Python program that counts the number of times a given digit appears in the ticket number.

Task

Write a recursive function to count the occurrences of a given digit in a ticket number.

Input Format
The first line contains an integer representing the Ticket Number.
The second line contains an integer representing the Lucky Digit.
Output Format

Display the number of times the lucky digit appears in the ticket number using the format:

Digit <Lucky Digit> appears <Count> times.
Sample Input
Enter Ticket Number:
1122334412

Enter Lucky Digit:
2
Sample Output
Digit 2 appears 3 times.
Sample Input 2
Enter Ticket Number:
987654321

Enter Lucky Digit:
5
Sample Output 2
Digit 5 appears 1 time.
Sample Input 3
Enter Ticket Number:
11111111

Enter Lucky Digit: 
2
Sample Output 3
Digit 2 appears 0 times'''


def count_digit(num, digit):
    if num == 0:
        return 0

    if num % 10 == digit:
        return 1 + count_digit(num // 10, digit)
    else:
        return count_digit(num // 10, digit)


ticket = int(input("Enter Ticket Number: "))
lucky = int(input("Enter Lucky Digit: "))

count = count_digit(ticket, lucky)

if count == 1:
    print(f"Digit {lucky} appears {count} time.")
else:
    print(f"Digit {lucky} appears {count} times.")


































