'''1.
=========================================
STUDENT CLUB MEMBERSHIP SYSTEM
=========================================

A college has two clubs:
1. Coding Club
2. Robotics Club

Store student IDs of both clubs using sets.

Menu:
1. Add Student to Coding Club
2. Add Student to Robotics Club
3. Display Students in Coding Club
4. Display Students in Robotics Club
5. Find Students in Both Clubs
6. Find Students Only in Coding Club
7. Find Students Only in Robotics Club
8. Display All Unique Club Members
9. Display Total Unique Club Members
10. Exit

Requirements:
- Use two sets.
- Apply intersection, difference, and union operations.'''




'''coding_club=set()
robotics_club=set()

while True:
  print("""\n
=========================================
STUDENT CLUB MEMBERSHIP SYSTEM
=========================================
Menu:
1. Add Student to Coding Club
2. Add Student to Robotics Club
3. Display Students in Coding Club
4. Display Students in Robotics Club
5. Find Students in Both Clubs
6. Find Students Only in Coding Club
7. Find Students Only in Robotics Club
8. Display All Unique Club Members
9. Display Total Unique Club Members
10. Exit""")
    
  choice = int(input("Enter choice: "))
  match choice:
    case 1:
      n = int(input("Enter Number of Students: "))
      for i in range(n):
        coding_club.add(input(f"Enter ID of student{i+1}: "))

    case 2:
      n = int(input("Enter Number of Students: "))
      for i in range(n):
        robotics_club.add(input(f"Enter ID of student{i+1}: "))
        
    case 3:
      print("\nStudents in Coding Club: ")
      for i in coding_club:
        print(i,end=" ")

    case 4:
      print("\nStudents in Robotics Club: ")
      for i in robotics_club:
        print(i,end=" ")

    case 5:
      print("\nStudents in Both Clubs: ")
      for i in coding_club.intersection(robotics_club):
        print(i,end=" ")

    case 6:
      print("\nStudents only in Coding Club: ")
      for i in coding_club.difference(robotics_club):
        print(i,end=" ")
    
    case 7:
      print("\nStudents only in Robotics Club: ")
      for i in robotics_club.difference(coding_club):
        print(i,end=" ")

    case 8:
      print("\nUnique Students in both Clubs: ")
      for i in robotics_club.union(coding_club):
        print(i,end=" ")

    case 9:
      print(f"\nTotal Unique Club Members: {len(robotics_club.union(coding_club))}")

    case 10:
      print("/n Thank you for visiting...")
      break'''



'''2.
=========================================
ONLINE COURSE ENROLLMENT SYSTEM
=========================================

An institute offers:
1. Python Course
2. Java Course

Store enrolled student email IDs using sets.

Menu:
1. Enroll Student in Python
2. Enroll Student in Java
3. Display Python Students
4. Display Java Students
5. Find Students Enrolled in Both Courses
6. Find Students Enrolled Only in Python
7. Find Students Enrolled Only in Java
8. Check Enrollment in Python Course
9. Display Total Unique Students
10. Exit

Requirements:
- Use two sets.
- Use membership operator (in).
- Use union, intersection and difference operations.'''




'''python_students=set()
java_students=set()

while True:
    print("""\n=========================================
ONLINE COURSE ENROLLMENT SYSTEM
=========================================
Menu:
1. Enroll Student in Python
2. Enroll Student in Java
3. Display Python Students
4. Display Java Students
5. Find Students Enrolled in Both Courses
6. Find Students Enrolled Only in Python
7. Find Students Enrolled Only in Java
8. Check Enrollment in Python Course
9. Display Total Unique Students
10. Exit
""")
    choice = int(input("Enter Choice: "))
    match choice:
        case 1:
            n = int(input("Enter number of Students: "))
            for i in range(n):
                python_students.add(input(f"Enter name of Student{i+1}: "))

        case 2:
            n = int(input("Enter number of Students: "))
            for i in range(n):
                java_students.add(input(f"Enter name of Student{i+1}: "))
        
        case 3:
            print("\nPython Students: ")
            for i in python_students:
                print(i,end=" ")
        
        case 4:
            print("\nJava Students: ")
            for i in java_students:
                print(i,end=" ")
            
        case 5:
            print("\nStudents enrolled in both courses: ")
            for i in  python_students.intersection(java_students):
                print(i,end=" ")
            
        case 6:
            print("\nStudents enrolled in only Python: ")
            for i in  python_students.difference(java_students):
                print(i,end=" ")
              
        case 7:
            print("\nStudents enrolled in only Java: ")
            for i in  java_students.difference(python_students):
                print(i,end=" ")

        case 8:
            i = input("\nStudents name to check Enrollment: ")
            if i in python_students:
              print("Student Enrolled")
            else:
              print("Student Not Enrolled")
        
        case 9:
            print(f"\nTotal unique students are : {len(python_students.union(java_students))}")
        
        case 10:
            print("Thanks for visiting ONLINE COURSE MANAGEMENT SYSTEM")
            break
        
        case _:
          print("Invalid choice")'''





'''3.
=========================================
WEBSITE VISITOR TRACKING SYSTEM
=========================================

A website stores unique visitor IDs.

Menu:
1. Add Visitor
2. Remove Visitor
3. Check Visitor
4. Display All Visitors
5. Count Unique Visitors
6. Clear Visitor Data
7. Exit

Requirements:
- Use a set to store visitor IDs.
- Duplicate visitor IDs should not be stored.
- Use add(), remove(), and membership operations.'''




'''visitor=set()

while True:
  print('''\n
=========================================
WEBSITE VISITOR TRACKING SYSTEM
=========================================
Menu:
1. Add Visitor
2. Remove Visitor
3. Check Visitor
4. Display All Visitors
5. Count Unique Visitors
6. Clear Visitor Data
7. Exit''')
  c = int(input("Enter choice: "))

  match c:
    case 1:
      n = int(input("Enter number of visitors: "))
      for i in range(n):
        visitor.add(input(f"Enter {i+1} visitor ID: "))
      
    case 2:
      t = input("Enter ID of visitor: ")
      for i in visitor:
        if i==t:
          visitor.remove(i)
          print(f"Successfully removed {t}")
          break
        else:
          print(f"{t} not found in Visitors list")
    
    case 3:
      t = input("Enter ID of visitor: ")
      if t in visitor:
        print("Valid visitor")
      else:
        print("Visitor not found")
    
    case 4:
      for i in visitor:
        print(i,end=" ")
      
    case 5:
      print(f"Total unique elements are {len(visitor)}")

    case 6:
      visitor.clear()
      print("There is no visitor left")

    case 7:
      print("Thanks for visiting VISITOR TRACKING SYSTEM ")
      break

    case _:
      print("Invalid choice")'''

'''4.
=========================================
FROZEN SET SUBJECT MANAGEMENT
=========================================

An institute offers fixed subjects:

Python
Java
MySQL
React
Spring Boot

These subjects cannot be modified after creation.

Menu:
1. Display Subjects
2. Search Subject
3. Count Subjects
4. Attempt to Add Subject
5. Exit

Requirements:
- Use Frozen Set.
- Show that modification is not allowed.'''


'''s = frozenset({"Python","Java","MySQL","React","Spring Boot"})

while True:
  print("""\n=========================================
FROZEN SET SUBJECT MANAGEMENT
=========================================
Menu:
1. Display Subjects
2. Search Subject
3. Count Subjects
4. Attempt to Add Subject
5. Exit
""")
  c = int(input("Enter choice: "))
  match c:
    case 1:
      for i in s:
        print(i,end=" ")
      print()

    case 2:
      search = input("\nEnter subject to search: ")
      if search in s:
        print("\nSubject exists")
      else:
        print("\nSubject not exist")

    case 3:
      print(f"\nTotal Subjects {len(s)}")

    case 4:
      a = input("Enter Subject: ")
      s.add(a)
    
    case 5:
      print("Thanks for visiting FROZEN SET SUBJECT MANAGEMENT...")
      break

    case _:
      print("Invalid choice")'''




'''5.
=========================================
LIBRARY ISBN MANAGER
=========================================

A library stores unique ISBN numbers of books.

Menu:
1. Add ISBN
2. Remove ISBN
3. Search ISBN
4. Display ISBN List
5. Count Books
6. Exit

Requirements:
- Use Set.
- Duplicate ISBNs are not allowed.'''

'''isbn_set = set()

while True:
  print("""\n=========================================
LIBRARY ISBN MANAGER
=========================================
Menu:
1. Add ISBN
2. Remove ISBN
3. Search ISBN
4. Display ISBN List
5. Count Books
6. Exit""")
  c = int(input("Enter choice: "))

  match c:
    case 1:
      n = int(input("Enter number of ISBNs to add: "))
      for i in range(n):
        isbn_set.add(input(f"Enter {i+1} ISBN: "))
      
    case 2:
      t = input("Enter ISBN to remove: ")
      if t in isbn_set:
        isbn_set.remove(t)
        print(f"Successfully removed {t}")
      else:
        print(f"{t} not found in ISBN list")
    
    case 3:
      t = input("Enter ISBN to search: ")
      if t in isbn_set:
        print("ISBN exists")
      else:
        print("ISBN not found")
    
    case 4:
      for i in isbn_set:
        print(i, end=" ")
      print()
      
    case 5:
      print(f"Total unique books are {len(isbn_set)}")

    case 6:
      print("Thanks for visiting LIBRARY ISBN MANAGER ")
      break

    case _:
      print("Invalid choice")'''



'''6.
=========================================
COMMON CHARACTER FINDER
=========================================

Enter two strings and find common characters.

Menu:
1. Enter First String
2. Enter Second String
3. Display Common Characters
4. Count Common Characters
5. Exit

Example:
String1: python
String2: typhoon

Output:
{p, t, h, o, n}'''

'''s1 = ""
s2 = ""
common=set()

while True:
  print("""\n=========================================
COMMON CHARACTER FINDER
=========================================
Menu:
1. Enter First String
2. Enter Second String
3. Display Common Characters
4. Count Common Characters
5. Exit""")
  c = int(input("Enter choice: "))

  match c:
    case 1:
      s1 = input("\nEnter first string: ")

    case 2:
      s2 = input("\nEnter second string: ")

    case 3:
      s1=set(s1)
      s2=set(s2)
      for i in s1.intersection(s2):
        print(i,end=" ")

    case 4:
      s1=set(s1)
      s2=set(s2)
      print(f"\nTotal common characters are {len(s1.intersection(s2))}")
    case 5:
      print("\nThanks for visiting COMMON CHARACTER FINDER ")
      break

    case _:
      print("Invalid choice")'''
        


'''7.
=========================================
MISSING ALPHABET FINDER
=========================================

Enter a sentence and find which
alphabets are missing.

Menu:
1. Enter Sentence
2. Display Missing Alphabets
3. Count Missing Alphabets
4. Exit

Requirements:
- Use Set containing a-z.'''

'''s = set("abcdefghijklmnopqrstuvwxyz")
sentence = ""

while True:
  print("""\n=========================================
MISSING ALPHABET FINDER
=========================================
Menu:
1. Enter Sentence
2. Display Missing Alphabets
3. Count Missing Alphabets
4. Exit""")
  c = int(input("Enter choice: "))

  match c:
    case 1:
      sentence = input("\nEnter sentence: ")

    case 2:
      missing = s.difference(set(sentence.lower()))
      print("\nMissing alphabets: ")
      for i in sorted(missing):
        print(i, end=" ")
      print()

    case 3:
      missing = s.difference(set(sentence.lower()))
      print(f"\nTotal missing alphabets: {len(missing)}")

    case 4:
      print("\nThanks for visiting MISSING ALPHABET FINDER ")
      break

    case _:
      print("Invalid choice")'''





'''8.
=========================================
ALLOWED CHARACTER VALIDATOR
=========================================

Allowed characters are:
A-Z, a-z, 0-9

Store allowed characters in a Frozen Set.

Menu:
1. Enter Username
2. Validate Username
3. Display Allowed Characters
4. Exit

Requirements:
- Use Frozen Set.
- Username should contain only allowed characters.'''

'''allowed = frozenset("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789")
username = ""

while True:
  print("""\n=========================================
ALLOWED CHARACTER VALIDATOR
=========================================
Menu:
1. Enter Username
2. Validate Username
3. Display Allowed Characters
4. Exit""")
  c = int(input("Enter choice: "))

  match c:
    case 1:
      username = input("\nEnter Username: ")

    case 2:
      if username == "":
        print("\nNo username entered yet. Please enter username first.")
      else:
        if set(username).issubset(allowed):
          print("\nUsername is Valid.")
        else:
          print("\nUsername is Invalid.")

    case 3:
      print("\nAllowed Characters: ")
      for i in sorted(allowed):
        print(i, end=" ")
      print()'''

    case 4:
      print("\nThanks for visiting ALLOWED CHARACTER VALIDATOR ")
      break

    case _:
      print("Invalid choice")



















