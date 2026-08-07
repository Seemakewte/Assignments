'''1) Hollow Pyramid
        *
       * *
      *   *
     *     *
    *********'''

'''n = int(input("enter n: "))
i=1
while i<=n: 
    space=1
    while space<=n-i:
        print(" ",end="")
        space+=1
    if i==1:
        print("*")
    elif i==n:
        space = 1
        while space <=(2 * n - 1):
            print("*", end="")
            space += 1
        print()
    else:
        print("*", end="")


        space = 1
        while space<=(2 * i - 3):
            print(" ", end="")
            space += 1

        print("*")
    i += 1'''

'''2) Hollow Rectangle
    *********
    *       *
    *       *
    *       *
    *********'''
        
'''n = int(input("Enter n: "))

i = 1

while i <= n:

    j = 1

    while j <= (2*n-1):
        if i == 1 or i == n or j == 1 or j == (2*n-1):
            print("*", end="")

        else:
            print(" ", end="")

        j += 1

    print()
    i += 1'''


'''3) X Star Pattern
    *   *
     * *
      *
     * *
    *   *'''

'''n = int(input("enter n: "))
for i in range(n):           # i = row index (0 to 4)
    for j in range(n):       # j = column index (0 to 4)
        if j == i or j == n - 1 - i:   # condition for X
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()'''


'''4) Vertical Diamond
       *
      * *
     *   *
    *     *
     *   *
      * *
       *'''

'''n=7
for i in range(n-1):
    for j in range(i,n-1):
        print(" ",end=" ")
    for j in range(i):
        if (j==0):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    for j in range(i+1):
        if (j==i):
            print("*",end=" ")
        else:
            print(" ",end=" ")

    print()

for i in range(n):
    for j in range(i):
        print(" ",end=" ")
    for j in range(i,n):
        if (j==i):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    for j in range(i,n-1):
        if (j==n-2):
            print("*",end=" ")
        else:
            print(" ",end=" ")

    print()'''


'''5) Number-Star Palindrome
    12344321
    123**321
    12****21
    1******1'''

'''n = 4
for i in range(1, n + 1):

    for j in range(1, n - i + 2):
        print(j, end="")

    for j in range(2 * (i - 1)):
        print("*", end="")

    for j in range(n - i + 1, 0, -1):
        print(j, end="")

    print()'''


'''6) Number Triangle with Dashes
    - - - - 1
    - - - 2 3
    - - 3 4 5
    - 4 5 6 7
    5 6 7 8 9'''

'''n = 5

for i in range(1, n + 1):

    for j in range(n - i):
        print("- ", end="")

    num = i

    for j in range(i):
        print(num, end=" ")
        num += 1

    print()'''


'''7) Reverse Number Triangle
    - - - -
    2 - - -
    4 3 - -
    6 5 4 -
    8 7 6 5'''

'''n = 5

for i in range(1, n + 1):

    start = 2 * (i - 1)

    # numbers print
    for j in range(i - 1):
        print(start - j, end=" ")

    # hyphen print
    for j in range(n - i):
        print("-", end=" ")

    print()'''



'''8) Border Number Pattern
    1 2 3 4 5
    2       5
    3       5
    4       5
    5 5 5 5 5'''


'''n = 5 
for i in range(1,n+1):
    for j in range(1,n+1):
        if i==1:
            print(j,end=" ")
        elif i==n:
            print(n,end=" ")
        elif j==1:
            print(i,end=" ")
        elif j==n:
            print(n,end=" ")
        else:
            print(" ",end=" ")
    print()'''


'''9) Hollow Diamond Square
    ***********
    ****   ****
    ***     ***
    **       **
    *         *
    *         *
    **       **
    ***     ***
    ****   ****
    ***********'''
'''n=5
for i in range(n,0,-1):   # for upper half 

    for j in range(i):
        print("*",end="")

    spaces = 2 * (n - i) 
    
    if spaces >0:
        for j in range(spaces):
             print(" ", end="")

    for j in range(i):
        print("*", end="")

    print()

for i in range(1,n+1):   # for lower half 

    for j in range(i):
        print("*",end="")

    spaces = 2 * (n - i) 
    
    if spaces >0:
    
        for j in range(spaces):
            print(" ", end="")

    for j in range(i):
        print("*", end="")

    print()'''


'''10) Slanted Star Block
    ****
     ****
      ****
       ****'''
'''n = 4

for i in range(n):

    for j in range(i):
        print(" ", end="")

    for j in range(n):
        print("*", end="")

    print()'''


'''11) Butterfly Number Pattern
    1      1
    12    21
    123  321
    12344321
    123  321
    12    21
    1      1'''

'''n = int(input("Enter number: "))

for i in range(1, n + 1):

    for j in range(1, i + 1):
        print(j, end="")

    spaces = 2 * (n - i)

    for j in range(spaces):
        print(" ", end="")

    for j in range(i, 0, -1):
        print(j, end="")

    print()

for i in range(n - 1, 0, -1):

    for j in range(1, i + 1):
        print(j, end="")

    spaces = 2 * (n - i)

    for j in range(spaces):
        print(" ", end="")

    for j in range(i, 0, -1):
        print(j, end="")

    print()'''


'''12) Hollow Diamond Numbers
       1
      2 2
     3   3
    4     4
     3   3
      2 2
       1'''

'''n = int(input("Enter number: "))

for i in range(1, n + 1):

    for j in range(n - i):
        print(" ", end="")

    print(i, end="")

    if i > 1:

        spaces = 2 * i - 3

        for j in range(spaces):
            print(" ", end="")

        print(i, end="")

    print()

for i in range(n - 1, 0, -1):

    for j in range(n - i):
        print(" ", end="")

    print(i, end="")

    if i > 1:

        spaces = 2 * i - 3

        for j in range(spaces):
            print(" ", end="")

        print(i, end="")

    print()'''

'''13) Number X Pattern
    1   5
     2 4
      3
     2 4
    1   5'''

'''n = int(input("enter n: "))
for i in range(1,n+1):          
    for j in range(1,n+1):     
        if j == i or j == n-i+1:   # condition for X
            print(j, end="")
        else:
            print(" ", end="")
    print()'''

'''14) Spiral Number Square
     1   2   3   4
    12  13  14   5
    11  16  15   6
    10   9   8   7'''

'''15) Zig-Zag Star
    *   *   *
      *   *
    *   *   *'''
'''n = int(input("Enter number: "))

for i in range(3):

    for j in range(n):

        if (i == 0 and j % 4 == 0) or \
           (i == 1 and j % 4 == 2) or \
           (i == 2 and j % 4 == 0):

            print("*", end=" ")

        else:
            print(" ", end=" ")

    print()'''


'''16) Palindrome Pyramid
            1
           121
          12321
         1234321
        123454321'''

'''n = int(input("Enter number: "))

for i in range(1, n + 1):

    for j in range(n - i):
        print(" ", end="")

    for j in range(1, i + 1):
        print(j, end="")

    for j in range(i - 1, 0, -1):
        print(j, end="")

    print()'''

'''17) Hollow Hourglass
    * * * * *
      *    *
       * *
        *
       * *
      *    *
    * * * * *'''
'''r=5
i=1
val=1
while i<=r:
    j=1
    while j<=r:
        if i==1 or i==r:
            print("*",end="")
        elif j==val or j==r-i+1:
            print("*",end="")
        else:
            print(" ",end="")
        j+=1
    print()
    val+=1
    i+=1'''


'''18) Binary Floyd Triangle
    1
    0 1
    1 0 1
    0 1 0 1'''
'''n = int(input("Enter number: "))

for i in range(1, n + 1):

    for j in range(1, i + 1):

        if (i + j) % 2 == 0:
            print(1, end=" ")
        else:
            print(0, end=" ")
    print()'''

'''19) Reverse Number Cross
    5   5
     4 4
      3
     4 4
    5   5'''
'''20) Continuous Diamond Numbers
           1
          2 3
         4 5 6
        7 8 9 10
         4 5 6
          2 3
           1'''
'''r = int(input("Enter r: "))

num = 1

for i in range(1, r + 1):
    print(" " * (r - i), end="")
    for j in range(i):
        print(num, end=" ")
        num += 1
    print()

num = num - i

for i in range(r - 1, 0, -1):
    print(" " * (r - i), end="")
    start = num
    for j in range(i):
        print(start, end=" ")
        start += 1
    num = num - i
    print()'''

'''21) Hollow Pyramid (Practice)
            *
           * *
          *   *
         *     *
        *********'''

'''n = int(input("Enter number: "))

for i in range(1, n + 1):

    for j in range(n - i):
        print(" ", end="")

    for j in range(1, 2 * i):

        if j == 1 or j == 2 * i - 1 or i == n:
            print("*", end="")
        else:
            print(" ", end="")

    print()'''
 


'''22) Inverted Hollow Pyramid
    *********
     *     *
      *   *
       * *
        *'''
'''n= int(input("Enter number: "))

for i in range(n, 0, -1):

    for j in range(n - i):
        print(" ", end="")

    for j in range(1, 2 * i):

        if j == 1 or j == 2 * i - 1 or i == n:
            print("*", end="")
        else:
            print(" ", end="")

    print() '''



'''23) Plus Star Pattern
          *
          *
    *********
          *
          *'''

'''n = 5

mid = n // 2

for i in range(n):

    for j in range(n):

        if i == mid or j == mid:
            print("*", end="")
        else:
            print(" ", end="")

    print()'''


'''24) Hollow X Pattern
    *   *
     * *
      *
     * *
    *   *'''

'''n = int(input("enter n: "))
for i in range(n):           # i = row index (0 to 4)
    for j in range(n):       # j = column index (0 to 4)
        if j == i or j == n - 1 - i:   # condition for X
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()'''


'''25) Number Sandglass
    123454321
     1234321
      12321
       121
        1
       121
      12321
     1234321
    123454321'''
'''r = int(input("Enter r: "))

for i in range(r, 0, -1):
    print(" " * (r - i), end="")
    for j in range(1, i + 1):
        print(j, end="")
    for j in range(i - 1, 0, -1):
        print(j, end="")
    print()

for i in range(2, r + 1):
    print(" " * (r - i), end="")
    for j in range(1, i + 1):
        print(j, end="")
    for j in range(i - 1, 0, -1):
        print(j, end="")
    print()'''


'''26) Right Hollow Number Triangle
    1
    12
    1 3
    1  4
    12345'''

'''r = int(input("Enter r: "))

for i in range(1, r + 1):
    for j in range(1, i + 1):
        if j == 1 or j == i or i == r:
            print(j, end="")
        else:
            print(" ", end="")
    print()'''

'''27) Continuous Number Pyramid
            1
           2 3
          4 5 6
         7 8 9 10'''

'''r = int(input("Enter r: "))
num = 1
for i in range(1, r + 1):
    print(" " *(r - i), end="")
    for j in range(i):
        print(num, end=" ")
        num += 1
    print()'''

'''28) Hollow Square
    *****
    *   *
    *   *
    *   *
    *****'''
'''r = int(input("Enter r: "))
for i in range(r):
    for j in range(r):
        if i == 0 or i == r - 1 or j == 0 or j == r - 1:
            print("*", end="")
        else:
            print(" ", end="")
    print()'''

'''29) Diagonal Number Square
    1 - - -
    - 2 - -
    - - 3 -
    - - - 4'''
'''r = int(input("Enter r: "))
for i in range(1, r + 1):
    for j in range(1, r + 1):
        if i == j:
            print(i, end=" ")
        else:
            print("-", end=" ")
    print()'''

'''30) Extended Slanted Star Block
    ****
     ****
      ****
       ****
        ****'''

'''r = int(input("Enter r: "))

for i in range(r):
    print(" " * i + "****")'''
















