'''1.Student Registration System – Longest Name

A school is organizing an inter-school cultural event. During the registration process, the coordinator notices that some students have very long names, which may not fit properly on the printed ID cards.

As a software developer, your task is to write a Python program that identifies the student with the longest name from the list of registered students using the reduce() function along with a lambda expression.

Input
students = ["Riya", "Christopher", "Aman", "Neha", "Siddharth"]
Expected Output
Student with the longest name: Christopher'''



'''from functools import reduce
n = int(input("Enter the number of students: "))

students = []

for i in range(n):
    name = input("Enter student name: ")
    students.append(name)

longest_name = reduce(lambda x, y: x if len(x) > len(y) else y, students)

print("Student with the longest name:", longest_name)'''



'''2.Hospital Management System – Oldest Patient

A hospital wants to give priority to the oldest patient during a free health check-up camp. The patient details are stored as tuples containing the patient's name and age.

As a Python developer, write a program to identify the oldest patient using the reduce() function with a lambda expression.

Input
patients = [
    ("Rahul", 45),
    ("Sneha", 62),
    ("Amit", 38),
    ("Kiran", 71),
    ("Pooja", 55)
]
Expected Output
Oldest Patient: Kiran'''


'''from functools import reduce

n = int(input("Enter the number of patients: "))

patients = []

for i in range(n):
    name = input("Enter patient name: ")
    age = int(input("Enter patient age: "))
    patients.append((name, age))

print("Patients =", patients)

oldest_patient = reduce(lambda x, y: x if x[1] > y[1] else y, patients)

print("Oldest Patient:", oldest_patient[0])'''





'''3.
Cricket Tournament – Highest Run Scorer

A cricket academy wants to reward the player who scored the highest number of runs in a tournament.

Write a Python program to identify the highest run scorer using reduce() and a lambda expression.

Input
players = [
    ("Virat", 78),
    ("Rohit", 102),
    ("Gill", 89),
    ("KL Rahul", 65),
    ("Iyer", 91)
]
Expected Output
Highest Run Scorer: Rohit'''



'''from functools import reduce

n = int(input("Enter the number of players: "))

players = []

for i in range(n):
    name = input("Enter players name: ")
    run = int(input("Enter run: "))
    players.append((name, run))

print("Players =", players)

highest=reduce(lambda x,y: x if x[1] > y[1] else y,players)
print("Highest Run Scorer:",highest[0])'''



'''4.
Assignment 10: Cyber Security (Strong Password Check)

A cybersecurity company considers a numeric password to be "strong" if every digit is even.

Task

Write a recursive function to check whether all digits of the given number are even.

Input 1
Enter Password:
248620
Output 1
Strong Password
Input 2
Enter Password:
248621
Output 2
Weak Password'''


'''def check_even(n):
        
    if n == 0:    # Base case
        return True
    
    if (n % 10) % 2 != 0: # last number check
        return False

    return check_even(n // 10)  # Recursive call


password = int(input("Enter Password: "))

if check_even(password):
    print("Strong Password")
else:
    print("Weak Password")'''



'''5.
 Hospital Record System (Search Digit)


A hospital stores patient IDs as numbers. The administrator wants to verify whether a specific digit exists in a patient ID.

Task

Write a recursive function to determine whether a given digit is present.

Input
Enter Patient ID:
5837264

Enter Digit:
7
Output
Digit Found'''


'''def search_digit(n, d):
    if n == 0:
        return False

    if n % 10 == d:
        return True

    return search_digit(n // 10, d)


patient_id = int(input("Enter Patient ID: "))
digit = int(input("Enter Digit: "))

if search_digit(patient_id, digit):
    print("Digit Found")
else:
    print("Digit Not Found")'''



'''6.Mobile Recharge System

A telecom company issues lucky recharge coupons only if the coupon number is prime.

Task

Write a recursive function to determine whether a given number is prime.

Input
Enter Coupon Number:
29
Output
Prime Number'''


'''def is_prime(n, i=2):
    if n <= 1:
        return False
    if i == n:
        return True
    if n % i == 0:
        return False
    return is_prime(n, i + 1)

coupon = int(input("Enter Coupon Number: "))

if is_prime(coupon):
    print("Prime Number")
else:
    print("Not a Prime Number")'''


'''

7.
Assignment: File Compression System (String Compression)

A file compression company wants to reduce the size of text files before storing them. One simple compression technique is to replace consecutive repeated characters with the character followed by its count.

For example:

AAABBCCCCD → A3B2C4D1

As a software developer, your task is to write a recursive Python program to compress a given string.

Task

Write a recursive function that compresses a string by counting consecutive occurrences of each character.

Input
Enter a String:
AAABBCCCCD
Output
Compressed String = A3B2C4D1
Sample Input 2
Enter a String:
WWWWXXYYZ
Sample Output 2
Compressed String = W4X2Y2Z1
Sample Input 3
Enter a String:
AAAAA
Sample Output 3
Compressed String = A5'''


def compress(s, i=0, count=1):
    if i == len(s) - 1:
        return s[i] + str(count)
    if s[i] == s[i + 1]:
        return compress(s, i + 1, count + 1)
    return s[i] + str(count) + compress(s, i + 1, 1)

string = input("Enter a String: ")

print("Compressed String =", compress(string))

























































