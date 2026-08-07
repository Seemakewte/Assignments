'''1.
=========================================================
        MATRIX OPERATIONS MANAGEMENT SYSTEM
=========================================================


A data analysis company stores numerical information in matrix form.
To help employees perform matrix-related operations efficiently,
the company wants a menu-driven application.

The application should allow the user to:

1. Add Two Matrices
2. Subtract Two Matrices
3. Compare Two Matrices
4. Exit

The user must enter the number of rows, columns, and all matrix
elements. The program should perform the selected operation and
display the result.

---------------------------------------------------------
Requirements
---------------------------------------------------------

1. Display the following menu repeatedly until the user chooses Exit.

   1. Add Two Matrices
   2. Subtract Two Matrices
   3. Compare Two Matrices
   4. Exit

2. Read the number of rows and columns from the user.

3. Read all elements of Matrix A and Matrix B from the user whenever
   required.

4. Based on the user's choice:

   Choice 1 - Add Two Matrices
   --------------------------------
   Add corresponding elements of both matrices and display
   the resultant matrix.

5. Choice 2 - Subtract Two Matrices
   --------------------------------
   Subtract corresponding elements of Matrix B from Matrix A
   and display the resultant matrix.

6. Choice 3 - Compare Two Matrices
   --------------------------------
   Check whether both matrices are equal.

   Two matrices are considered equal if:
   - They have the same dimensions.
   - Corresponding elements are equal.

   Display:
   "Matrices are Equal"
   or
   "Matrices are Not Equal"

7. Choice 4 - Exit
   --------------------------------
   Display:
   "Thank You for Using Matrix Operations Management System"

---------------------------------------------------------
Sample Input/Output
---------------------------------------------------------

Menu
1. Add Two Matrices
2. Subtract Two Matrices
3. Compare Two Matrices
4. Exit

Enter your choice: 1

Enter number of rows: 2
Enter number of columns: 2

Enter Matrix A:
1 2
3 4

Enter Matrix B:
5 6
7 8

Result Matrix:
6 8
10 12

---------------------------------------------------------

Menu
1. Add Two Matrices
2. Subtract Two Matrices
3. Compare Two Matrices
4. Exit

Enter your choice: 3

Enter number of rows: 2
Enter number of columns: 2

Enter Matrix A:
1 2
3 4

Enter Matrix B:
1 2
3 4

Output:
Matrices are Equal

---------------------------------------------------------

Menu
1. Add Two Matrices
2. Subtract Two Matrices
3. Compare Two Matrices
4. Exit

Enter your choice: 4

Output:
Thank You for Using Matrix Operations Management System

========================================================='''


'''while True:
   print("""\n=========================================================
        MATRIX OPERATIONS MANAGEMENT SYSTEM
=========================================================
1. Add Two Matrices
2. Subtract Two Matrices
3. Compare Two Matrices
4. Exit""")
   choice  = int(input("Enter your choice: "))
   match (choice):
      case 1:
         rows = int(input("Enter number of Rows: "))
         cols = int(input("Enter number of columns: "))

         matrix1=[]
         #taking input elements from user for matrix1
         for i in range(rows):
            row=[]
            for j in range(cols):
               row.append(int(input(f"{j+1} Element: ")))
            matrix1.append(row)


         matrix2=[]
         #taking input elements from user for matrix1
         for i in range(rows):
            row=[]
            for j in range(cols):
               row.append(int(input(f"{j+1} Element: ")))
            matrix2.append(row)

         result=[]
         for i in range(len(matrix1)):
            row=[]
            for j in range(len(matrix1[i])):
               row.append(matrix1[i][j]+matrix2[i][j])
            result.append(row)
         
         print("\nMatrix1: ")
         for i in matrix1:
            for j in i:
               print(j,end=" ")
            print()
         
         print("\nMatrix2: ")
         for i in matrix2:
            for j in i:
               print(j,end=" ")
            print()
         
         print("\nAddition: ")
         for i in result:
            for j in i:
               print(j,end=" ")
            print()

      case 2:
         rows = int(input("Enter number of Rows: "))
         cols = int(input("Enter number of columns: "))

         matrix1=[]
         #taking input elements from user for matrix1
         for i in range(rows):
            row=[]
            for j in range(cols):
               row.append(int(input(f"{j+1} Element: ")))
            matrix1.append(row)


         matrix2=[]
         #taking input elements from user for matrix1
         for i in range(rows):
            row=[]
            for j in range(cols):
               row.append(int(input(f"{j+1} Element: ")))
            matrix2.append(row)

         result=[]
         for i in range(len(matrix1)):
            row=[]
            for j in range(len(matrix1[i])):
               row.append(matrix2[i][j]-matrix1[i][j])
            result.append(row)
         
         print("\nMatrix1: ")
         for i in matrix1:
            for j in i:
               print(j,end=" ")
            print()
         
         print("\nMatrix2: ")
         for i in matrix2:
            for j in i:
               print(j,end=" ")
            print()
         
         print("\nSubstraction: ")
         for i in result:
            for j in i:
               print(j,end=" ")
            print()
      case 3:
         equal=True
         rows = int(input("Enter number of Rows: "))
         cols = int(input("Enter number of columns: "))

         matrix1=[]
         #taking input elements from user for matrix1
         for i in range(rows):
            row=[]
            for j in range(cols):
               row.append(int(input(f"{j+1} Element: ")))
            matrix1.append(row)


         matrix2=[]
         #taking input elements from user for matrix1
         for i in range(rows):
            row=[]
            for j in range(cols):
               row.append(int(input(f"{j+1} Element: ")))
            matrix2.append(row)

         
         print("\nMatrix1: ")
         for i in matrix1:
            for j in i:
               print(j,end=" ")
            print()
         
         print("\nMatrix2: ")
         for i in matrix2:
            for j in i:
               print(j,end=" ")
            print()
         
         for i in range(rows):
            for j in range(cols):
               if matrix1[i][j] != matrix2[i][j]:
                   equal = False
                   break 
         if not equal:
            break  

         # Final Output
         print()
         if equal:
            print("Matrices are equal")
         else:
            print("Matrices are not equal")

         # if equal==True:
         #     print("Matrices are equal")
         # else:
         #    print("Matrices are not equal")

      case 4:
         print("Thank You for Using Matrix Operations Management System")
         break'''





'''2.

=========================================================
            MATRIX ANALYSIS SYSTEM
=========================================================


A research laboratory stores experimental data in matrix form.
Scientists want a program that can analyze the matrix and provide
different statistics through a menu-driven application.

The application should allow the user to:

1. Count Prime Numbers Row-wise
2. Count Perfect Numbers Column-wise
3. Display Row-wise Sum
4. Exit

---------------------------------------------------------
Requirements
---------------------------------------------------------

1. Display the following menu repeatedly until the user selects Exit.

   1. Count Prime Numbers Row-wise
   2. Count Perfect Numbers Column-wise
   3. Display Row-wise Sum
   4. Exit

2. Read the number of rows and columns from the user.

3. Read all matrix elements from the user.

4. Based on the user's choice:

   Choice 1 - Count Prime Numbers Row-wise
   ---------------------------------------
   Count and display the number of prime numbers present
   in each row of the matrix.

5. Choice 2 - Count Perfect Numbers Column-wise
   --------------------------------------------
   Count and display the number of perfect numbers present
   in each column of the matrix.

   Note:
   A perfect number is a number that is equal to the sum
   of its proper divisors.

   Examples:
   6  = 1 + 2 + 3
   28 = 1 + 2 + 4 + 7 + 14

6. Choice 3 - Display Row-wise Sum
   --------------------------------
   Calculate and display the sum of each row.

7. Choice 4 - Exit
   --------------------------------
   Display:
   "Thank You for Using Matrix Analysis System"

---------------------------------------------------------
Sample Input/Output
---------------------------------------------------------

Menu
1. Count Prime Numbers Row-wise
2. Count Perfect Numbers Column-wise
3. Display Row-wise Sum
4. Exit

Enter your choice: 1

Enter rows: 3
Enter columns: 3

Enter matrix elements:
2 4 5
6 7 8
11 28 13

Output:
Row 1 Prime Count = 2
Row 2 Prime Count = 1
Row 3 Prime Count = 2

---------------------------------------------------------

Menu
1. Count Prime Numbers Row-wise
2. Count Perfect Numbers Column-wise
3. Display Row-wise Sum
4. Exit

Enter your choice: 2

Output:
Column 1 Perfect Number Count = 1
Column 2 Perfect Number Count = 1
Column 3 Perfect Number Count = 0

---------------------------------------------------------

Menu
1. Count Prime Numbers Row-wise
2. Count Perfect Numbers Column-wise
3. Display Row-wise Sum
4. Exit

Enter your choice: 3

Output:
Row 1 Sum = 11
Row 2 Sum = 21
Row 3 Sum = 52

---------------------------------------------------------

Menu
1. Count Prime Numbers Row-wise
2. Count Perfect Numbers Column-wise
3. Display Row-wise Sum
4. Exit

Enter your choice: 4

Output:
Thank You for Using Matrix Analysis System

========================================================='''




'''while True:
   print("""=========================================================
            MATRIX ANALYSIS SYSTEM
=========================================================
      
1. Count Prime Numbers Row-wise
2. Count Perfect Numbers Column-wise
3. Display Row-wise Sum
4. Exit""")
   
   choice  = int(input("Enter your choice: "))
   match (choice):
      case 1:
         rows = int(input("Enter number of Rows: "))
         cols = int(input("Enter number of columns: "))

         matrix1=[]
         #taking input elements from user for matrix1
         for i in range(rows):
            row=[]
            for j in range(cols):
               row.append(int(input(f"{j+1} Element: ")))
            matrix1.append(row)

         #primes
         for i in range(len(matrix1)):
            count=0
            for j in range(len(matrix1[i])):
               if matrix1[i][j]:
                  for k in range(2,matrix1[i][j]):
                     if matrix1[i][j]%k==0:
                        break
                  else:
                     count+=1
            print(f"Row {i+1} Prime Count: {count}")

      case 2:
         rows = int(input("Enter number of Rows: "))
         cols = int(input("Enter number of columns: "))

         matrix1 = []
         for i in range(rows):
            row = []
            for j in range(cols):
               row.append(int(input(f"{j+1} Element: ")))
            matrix1.append(row)

         for i in range(len(matrix1[0])):
            count = 0
            for j in range(len(matrix1)):
               val = matrix1[j][i]
               d_sum=0
               for k in range(1,val):
                  if val%k==0:
                     d_sum+=k
               if d_sum==val:
                  count+=1
            print(f"{i+1} Column Perfect  Number Count: {count}")
      
      case 3:
         rows = int(input("Enter number of Rows: "))
         cols = int(input("Enter number of columns: "))

         matrix1 = []
         for i in range(rows):
            row = []
            for j in range(cols):
               row.append(int(input(f"{j+1} Element: ")))
            matrix1.append(row)

         for i in range(len(matrix1)):
            sum=0
            for j in range(len(matrix1[i])):
               sum += matrix1[i][j]
            print(f"{i+1} Row sum is {sum}")

      case 4:
         print("Thank You for Using Matrix Analysis System")
         break'''



'''3.

=========================================================
         MATRIX QUALITY CHECK SYSTEM
=========================================================

Scenario

A manufacturing company records quality inspection values in
matrix form. The Quality Control team wants a menu-driven
application to analyze the inspection data and generate reports.

The application should allow the user to:

1. Count Armstrong Numbers Row-wise
2. Count Palindrome Numbers Column-wise
3. Display Average of Each Row
4. Exit

---------------------------------------------------------
Requirements
---------------------------------------------------------

1. Display the following menu repeatedly until the user selects Exit.

   1. Count Armstrong Numbers Row-wise
   2. Count Palindrome Numbers Column-wise
   3. Display Average of Each Row
   4. Exit

2. Read the number of rows and columns from the user.

3. Read all matrix elements from the user.

4. Based on the user's choice:

   Choice 1 - Count Armstrong Numbers Row-wise
   -------------------------------------------
   Count and display the number of Armstrong numbers
   present in each row.

   Examples:
   153, 370, 371, 407

5. Choice 2 - Count Palindrome Numbers Column-wise
   -----------------------------------------------
   Count and display the number of palindrome numbers
   present in each column.

   Examples:
   121, 131, 444, 1221

6. Choice 3 - Display Average of Each Row
   --------------------------------------
   Calculate and display the average of each row.

7. Choice 4 - Exit
   --------------------------------------
   Display:
   "Thank You for Using Matrix Quality Check System"

---------------------------------------------------------
Sample Input/Output
---------------------------------------------------------

Menu
1. Count Armstrong Numbers Row-wise
2. Count Palindrome Numbers Column-wise
3. Display Average of Each Row
4. Exit

Enter your choice: 1

Enter rows: 3
Enter columns: 3

Enter matrix elements:
153 121 10
370 22 44
407 15 131

Output:
Row 1 Armstrong Count = 1
Row 2 Armstrong Count = 1
Row 3 Armstrong Count = 1

---------------------------------------------------------

Enter your choice: 2

Output:
Column 1 Palindrome Count = 0
Column 2 Palindrome Count = 3
Column 3 Palindrome Count = 2

========================================================='''


'''while True:
    print("""\n=========================================================
         MATRIX QUALITY CHECK SYSTEM
=========================================================
1. Count Armstrong Numbers Row-wise
2. Count Palindrome Numbers Column-wise
3. Display Average of Each Row
4. Exit""")
    
    choice = int(input("Enter your choice: "))
    match (choice):
        case 1:
            rows = int(input("Enter number of Rows: "))
            cols = int(input("Enter number of columns: "))

            matrix1 = []
            for i in range(rows):
                row = []
                for j in range(cols):
                    row.append(int(input(f"{j+1} Element: ")))
                matrix1.append(row)

            for i in range(len(matrix1)):
                count = 0  
                for j in range(len(matrix1[i])):
                    v = matrix1[i][j]
                    power = len(str(matrix1[i][j]))
                    digit_sum = 0
                    while v > 0:
                        digit = v % 10
                        digit_sum += digit ** power
                        v = v // 10
                    if digit_sum == matrix1[i][j]:
                        count += 1
                print(f"Row {i+1} Armstrong Count = {count}")
            
        case 2:
            rows = int(input("Enter number of Rows: "))
            cols = int(input("Enter number of columns: "))

            matrix1 = []
            for i in range(rows):
                row = []
                for j in range(cols):
                    row.append(int(input(f"{j+1} Element: ")))
                matrix1.append(row)

            print("\nMatrix1: ")
            for i in matrix1:
                for j in i:
                    print(j, end=" ")
                print()

            for i in range(len(matrix1[0])):
                count = 0
                for j in range(len(matrix1)):
                    val = matrix1[j][i]
                    is_palindrome = True
                    if str(val) != str(val)[::-1]:
                        is_palindrome = False
                    if is_palindrome:
                        count += 1
                print(f"Column {i+1} Palindrome Count = {count}")

        case 3:
            rows = int(input("Enter number of Rows: "))
            cols = int(input("Enter number of columns: "))

            matrix1 = []
            for i in range(rows):
                row = []
                for j in range(cols):
                    row.append(int(input(f"{j+1} Element: ")))
                matrix1.append(row)

            print("\nMatrix: ")
            for i in matrix1:
                for j in i:
                    print(j, end=" ")
                print()
            k = 0    
            for i in matrix1:
                d_sum = 0
                for j in i:
                    d_sum += j
                print(f"Row {k+1} Average = {d_sum/len(i)}")
                k += 1

        case 4:
            print("Thank You for Using Matrix Quality Check System")
            break'''




'''4.

=========================================================
        MATRIX DIAGONAL ANALYSIS SYSTEM
=========================================================

Scenario

A security company stores surveillance data in matrix form.
The analyst wants a menu-driven application to examine the
diagonal elements of the matrix and generate reports.

The application should allow the user to:

1. Display Main Diagonal Elements
2. Display Secondary Diagonal Elements
3. Compare Main and Secondary Diagonal Sums
4. Exit

---------------------------------------------------------
Requirements
---------------------------------------------------------

1. Display the following menu repeatedly until the user selects Exit.

   1. Display Main Diagonal Elements
   2. Display Secondary Diagonal Elements
   3. Compare Main and Secondary Diagonal Sums
   4. Exit

2. Read the size of a square matrix from the user.

3. Read all matrix elements from the user.

4. Based on the user's choice:

   Choice 1 - Display Main Diagonal Elements
   -----------------------------------------
   Display all elements present in the main diagonal.

5. Choice 2 - Display Secondary Diagonal Elements
   ----------------------------------------------
   Display all elements present in the secondary diagonal.

6. Choice 3 - Compare Main and Secondary Diagonal Sums
   ---------------------------------------------------
   Calculate the sum of both diagonals and display:

   - Main Diagonal Sum
   - Secondary Diagonal Sum
   - Which diagonal has the greater sum
   - Or whether both sums are equal

7. Choice 4 - Exit
   -----------------------------------------
   Display:
   "Thank You for Using Matrix Diagonal Analysis System"

---------------------------------------------------------
Sample Input/Output
---------------------------------------------------------

Enter size of matrix: 3

Enter matrix elements:

1 2 3
4 5 6
7 8 9

Menu
1. Display Main Diagonal Elements
2. Display Secondary Diagonal Elements
3. Compare Main and Secondary Diagonal Sums
4. Exit

Enter your choice: 1

Output:
Main Diagonal Elements:
1 5 9

---------------------------------------------------------

Enter your choice: 2

Output:
Secondary Diagonal Elements:
3 5 7

---------------------------------------------------------

Enter your choice: 3

Output:
Main Diagonal Sum = 15
Secondary Diagonal Sum = 15
Both Diagonal Sums are Equal

========================================================='''




'''while True:
    print("""=========================================================
            MATRIX DIAGONAL ANALYSIS SYSTEM
=========================================================
1. Display Main Diagonal Elements
2. Display Secondary Diagonal Elements
3. Compare Main and Secondary Diagonal Sums
4. Exit""")
    choice = int(input("Enter choice: "))
    match (choice):
        case 1:
            n = int(input("Enter size of square matrix: "))
            matrix=[]
            for i in range(n):
                row=list(map(int,input().split(maxsplit=n)))
                matrix.append(row)
            
            main_sum=0
            print("Main Diagonal elements: ")
            for i in range(len(matrix)):
                main_sum+=matrix[i][i]
                print(matrix[i][i],end=" ")
            print()

        case 2:
            n = int(input("Enter size of square matrix: "))
            matrix = []

            for i in range(n):
                row = list(map(int, input().split()))
                matrix.append(row)
            
            second_sum=0
            print("Secondary Diagonal Elements:")
            for i in range(n):
                second_sum+=matrix[i][n-1-i]
                print(matrix[i][n - 1 - i], end=" ")
            print()
        case 3:
            n = int(input("Enter size of square matrix: "))
            matrix = []

            for i in range(n):
                row = list(map(int, input().split()))
                matrix.append(row)
            main_sum=0
            print("Main Diagonal elements: ")
            for i in range(len(matrix)):
                main_sum+=matrix[i][i]
                print(matrix[i][i],end=" ")
            print()

            second_sum=0
            print("Secondary Diagonal Elements:")
            for i in range(n):
                second_sum+=matrix[i][n-1-i]
                print(matrix[i][n - 1 - i], end=" ")
            print()
            if main_sum>second_sum:
                print("Main Diagonal sum is Greater")
            elif main_sum<second_sum:
                print("Secondary Diagonal sum is Greater")
            else:
                print("Both Diagonal sum is Equal")

        case 4:
            print("Thank You for Using Matrix Diagonal Analysis System")
            break'''


























