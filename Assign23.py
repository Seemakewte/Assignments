'''1.*****'''
'''n=5
for i in range(5):
    print("*",end="")'''

'''2.
*
*
*
*
*'''
'''n=5 
for i in range(5):
    print("*")'''

'''3.
*
 *
  *
   *
    *'''
'''n=5
for i in range(5):
    for j in range(i):
        print(" ", end="")
    print("*")'''

'''4.
*****
*****
*****
*****
*****'''
'''n=5
for i in range(n):
    for j in range(n):
        print("*",end="")
    print()'''

'''5.
12345
12345
12345
12345
12345'''
'''n = int(input("enter n: "))
for i in range(1,n+1):
    for j in range(1,n+1):
        print(j,end="")
    print()'''

'''6.
11111
22222
33333
44444
55555'''
'''n = int(input("enter n: "))
for i in range(1,n+1):
    for j in range(1,n+1):
        print(i,end="")
    print()'''

'''7.
1
00
111
0000
11111'''
'''n = int(input("enter n: "))
for i in range(1, n + 1):
    if i % 2 != 0:
        print("1" * i)
    else:
        print("0" * i)'''

'''8.
*
**
***
****
*****'''
'''n=int(input("enter n: "))
for i in range(1,n+1):
    print("*" * i)'''

'''9.
1
12
123
1234
12345'''

'''n = int(input("enter n: "))
for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(j, end="")
    print()'''

'''10.
1
22
333
4444
55555'''

'''r=5
for i in range(1,r+1):
    for j in range(i):
        print(i,end="")
    print()'''
    
'''11.
A
AB
ABC
ABCD
ABCDE'''
'''n = int(input("enter n: "))
for i in range(1, n + 1):
    ch = 65
    for j in range(1, i + 1):
        print(chr(ch),end="")
        ch += 1
    print()'''

'''12.
a
ab
abc
abcd
abcde'''
'''n = int(input("enter n: "))
for i in range(1,n+1):
    ch=97
    for j in range(1,i+1):
        print(chr(ch),end="")
        ch+=1
    print()'''

'''13.
1
01
101
0101
10101'''

'''r = int(input("enter r: "))
for i in range(1,r+1):
    for j in range(1,i+1):
        if (i+j)%2==0:
            print(1,end="")
        else:
            print(0,end="")
    print()'''

'''14.
1
23
456
78910'''

'''r=int(input("enter r: "))
num=1#1,2,3,4print 
for i in range(1,r+1):
    for j in range(1,i+1):
        print(num,end="")
        num+=1
    print()'''
        
'''15.
A
BB
CCC
DDDD
EEEEE'''
'''r=int(input("enter r: "))
for i in range(1,r+1):
    ch=65+i-1
    for j in range(1,i+1):
        print(chr(ch),end="")

    print()'''

'''16.
a
bc
def
ghij
klmno'''
'''r= int(input("enter r: "))
ch=97
for i in range(1,r+1):
    for j in range(1,i+1):
        print(chr(ch),end="")
        ch+=1
    print()'''

'''17.
*
##
***
####
*****'''

'''r=int(input("enter r: "))
for i in range(1,r+1):
    for j in range(i):
        if i%2==0:
            print("#",end="")
        else:
            print("*",end="")
    print()'''


'''18.
1
10
101
1010
10101'''
'''r=int(input("enter r: "))
for i in range(1,r+1):
    for j in range(1,i+1):
        if j%2==0: 
            print("0",end="")
        else:
            print("1",end="")
    print()'''           

'''19.
*
** 
* *
*  *
*****'''

'''r = int(input("enter r: "))
for i in range(1,r+1):
    for j in range(1,i+1):
        if j==1 or j==i or i==r:
            print("*",end="")
        else:
            print(" ",end="")
    print()'''

'''20.
1
12
1 3
1  4
12345'''

'''r = int(input("enter r: "))
for i in range(1,r+1):
    for j in range(1,i+1):
        if j==1 or j==i or i==r:
            print(j,end="")
        else:
            print(" ",end="")
    print()'''

'''21.
1
22
3 3 
4  4
55555'''
'''r=int(input("enter r: "))
for i in range(1,r+1):
    for j in range(1,r+1):
        if i==j or j==1 or i==r:
            print(i,end="")
        else:
            print(" ",end="")
    print()'''

'''22.
A
AB 
A C
A  D
ABCDE'''
'''r=int(input("enter r: "))
for i in range(1,r+1):
    ch=65
    for j in range(1,i+1):
        if j==1 or j==i or i==r:
            print(chr(ch),end="")
        else:
            print(" ",end="")
        ch+=1
    print()'''

'''23.
a
bc
d f
g  j
klmno'''

'''r = int(input("enter r: "))
ch=97
for i in range(1,r+1):
    for j in range(1,i+1):
        if j==1 or j==i or i==r: 
            print(chr(ch),end="")
        else:
            print(" ",end="")
        ch+=1
    print()'''

'''24.
*
** 
*@*
*@@*
*****'''
'''r=int(input("enter r: "))
for i in range(1,r+1):
    for j in range(1,i+1):
        if j==1 or j==i or i==r:
            print("*",end="")
        else:
            print("@",end="")
    print()'''

'''25.
5
54
543
5432
54321'''

'''r=int(input("enter r: "))
for i in range(1,r+1):
    for j in range(r,r-i,-1):
        print(j,end="")
    print()'''

'''26.
*
*#
*#*
*#*#
*#*#*'''
'''r=int(input("enter r: "))
for i in range(1,r+1):
    for j in range(1,i+1):
        if j%2==0: 
            print("#",end="")
        else:
            print("*",end="")
    print()'''
'''27.
1
10
1 1
1  0
10101'''
'''r=int(input("enter r: "))
for i in range(1,r+1):
    for j in range(1,i+1):
        if j==1 or j==i or i==r:
            if j%2==0: 
                print("0",end="")
            else:
                print("1",end="")
        else:
            print(" ",end="")
    print()'''
'''28.
1
123
12345
1234567
123456789'''

'''r=int(input("enter r: "))
for i in range(1,r+1):
    for j in range(1,i*2):
        print(j,end="")
    else:
        print()'''
'''29.
1
222
33333
4444444
555555555'''
'''r=int(input("enter r: "))
for i in range(1,r+1):
    for j in range(1,i*2):
        print(i,end="")
    print()'''

'''30.
*****
****
***
**
*'''
'''r=int(input("enter r: "))
for i in range(r,0,-1):
    for j in range(i):
        print("*",end="")
    print()'''

'''31.
12345
1234
123
12
1'''
'''r=int(input("enter r: "))
for i in range(r,0,-1):
    for j in range(1,i+1):
        print(j,end="")
    print()'''   

'''32.
55555
4444
333
22
1'''
'''r=int(input("enter r: "))
for i in range(r,0,-1):
    for j in range(i):
        print(i,end="")
    print()'''

'''33.
ABCDE
ABCD
ABC
AB
A'''

'''r=int(input("enter r: "))
for i in range(r,0,-1):
    ch=65
    for j in range(1,i+1):
        print(chr(ch),end="")
        ch+=1
    print()'''

'''34.
EEEEE
DDDD
CCC
BB
A'''

'''r=int(input("enter r: ")) 
for i in range(r,0,-1):
    ch=chr(64+i)
    for j in range(1,i+1):
        print(ch,end="")
        
    print()'''
'''35.
*****
*  *
* *
**
*'''   
'''r=int(input("enter r: "))
for i in range(r,0,-1):
    for j in range(1,i+1):
        if j==1 or j==i or i==r :
            print("*",end="")
        else:
            print(" ",end="")
    print()'''
'''36.
ABCDE
A  D
A C
AB
A'''
'''r=int(input("enter r: "))
for i in range(r,0,-1):
    ch=65
    for j in range(1,i+1):
        if j==1 or j==i or i==r :
            print(chr(ch),end="")
        else:
            print(" ",end="")
        ch+=1
    print()'''

'''37.
*****
####
***
##
*'''
'''r=int(input("enter r: "))
for i in range(r,0,-1):
    for j in range(1,i+1):
        if i%2!=0:
            print("*",end="")
        else:
            print("#",end="")
    print()'''
'''38.
55555
4  4
3 3
22
1'''
'''r=int(input("enter r: "))
for i in range(r,0,-1):
    for j in range(1,i+1):
        if j==1 or j==i or i==r:
            print(i,end="")
        else:
            print(" ",end="")
    print()'''
'''39.
123456
54321
1234
321
12
1'''
'''r=int(input("enter r: "))
for i in range(r,0,-1):
    if i%2==0:
        for j in range(1,i+1):
            print(j, end="")
    else:
        for j in range(i,0,-1):
            print(j, end="")
    print()'''

'''40.
*
**
****
*******
***********'''
'''r=int(input("enter r: "))
for i in range(1, r + 1):
    stars = 1 + (i - 1) * i // 2
    for j in range(stars):
        print("*", end="")
    print()'''

'''41.
A
BCD
EFGHI
JKLMNOP'''

'''r=int(input("enter r: "))
ch = 65
for i in range(1, r + 1):
    for j in range(2 * i - 1):
        print(chr(ch), end="")
        ch += 1
    print()'''
'''42.
54321
5432
543
54
5'''
'''r=int(input("enter r: "))
forr i in range(r):
    for j in range(r,i,-1):
        print(j,end="")
    print()'''

'''43.
    1
   12
  123
 1234
12345'''
'''r=int(input("enter r: "))
for i in range(1, r + 1):
    for j in range(r - i):
        print(" ", end="")
    for j in range(1, i + 1):
        print(j, end="")
    print()'''

'''44.
    1
   22
  333
 4444
55555'''
'''r=int(input("enter rows: "))
for i in range(1,r+1):
    for j in range(r-i):
        print(" ",end="")
    for j in range(i):
        print(i,end="")
    print()'''

'''45.
    5
   44
  333
 2222
11111'''
'''r=int(input("enter rows: "))
k=1
for i in range(r,0,-1):
    for j in range(i-1):
        print(" ",end="")
    for j in range(k):
        print(i,end="")
    k+=1
    print()'''
'''46. 
    A
   AB
  ABC
 ABCD
ABCDE'''
'''r=int(input("enter r: "))
for i in range(1, r + 1):
    ch=65
    for j in range(r - i):
        print(" ", end="")
    for j in range(1, i + 1):
        print(chr(ch), end="")
        ch+=1
    print()'''
'''48.
    1
   11
  1*1
 1**1
11111'''
'''r=int(input("enter rows: "))
for i in range(1,r+1):
    for j in range(r-i):
        print(" ",end="")
    for j in range(1,i+1):
        if i==1 or i==r or j==1 or j==i:
            print("1",end="")
        else:
            print("*",end="")
    print()'''

'''49.
    A
   AB
  A_C
 A__D
ABCDE'''
'''r=int(input("enter rows: "))
for i in range(1,r+1):
    for j in range(r-i):
        print(" ",end="")
    ch=65
    for j in range(1,i+1):
        if i==1 or i==r or j==1 or j==i:
            print(chr(ch),end="")
        else:
            print("_",end="")
        ch+=1
    print()'''

'''50.
    1
   10
  101
 1010
10101'''
'''r=int(input("enter r: "))
for i in range(1,r+1):
    for j in range(r-i):
        print(" ",end="")
    for j in range(1,i+1):
        if j%2==0: 
            print("0",end="")
        else:
            print("1",end="")
    print()'''

'''51.
12345
 1234
  123
   12
    1'''
'''r = int(input("Enter r: "))
for i in range(r):
    for s in range(i):
        print(" ", end="")
    for j in range(1, r - i + 1):
        print(j,end="")
    print()'''

'''52.
55555
 4444
  333
   22
    1'''
'''r=int(input("enter r: "))
for i in range(r):
    for s in range(i):
        print(" ",end="")
    for j in range(r-i):
        print(r-i,end="")
    print()'''

'''53.
12345
 1__4
  1_3
   12
    1'''

'''r = int(input("Enter r: "))
for i in range(r):
    for s in range(i):
        print(" ", end="")
    if i == 0:
        for j in range(1, r + 1):
            print(j, end="")
    else:
        print("1", end="")
        for u in range(r - i - 2):
            print("_", end="")
        if i != r - 1:
            print(r - i, end="")
    print()'''

'''54.
12345
 1234
  123
   12
    1'''
'''r = int(input("Enter r: "))
for i in range(r):
    for s in range(i):
        print(" ", end="")
    for j in range(1, r - i + 1):
        print(j, end="")
    print()''' 

'''55.
11111
 2222
  333
   44
    5'''
'''r = int(input("Enter r: "))
for i in range(r):
    for s in range(i):
        print(" ", end="")
    for j in range(r - i):
        print(i + 1, end="")
    print()'''

'''56.
     *
    **
   ***
  ****
 *****'''
'''r = int(input("Enter r: "))
for i in range(r):
    for s in range(r - i - 1):
        print(" ", end="")
    for j in range(i + 1):
        print("*", end="")
    print()'''

'''57.
     1
    12
   123
  1234
 12345'''
'''r = int(input("Enter r: "))
for i in range(r):
    for s in range(r - i - 1):
        print(" ",end="")
    for j in range(1,i + 2):
        print(j,end="")
    print()'''


'''58.
      A
     AB
    ABC
   ABCD
  ABCDE'''
'''r = int(input("Enter r: "))
for i in range(r):
    for s in range(r - i - 1):
        print(" ", end="")
    for j in range(i + 1):
        print(chr(65 + j), end="")
    print()'''

'''59.
     X
    XX
   X_X
  X__X
 XXXXX'''
'''r = int(input("Enter r: "))
for i in range(r):
    for s in range(r - i - 1):
        print(" ", end="")
    for j in range(i + 1):
        if i == r - 1:
            print("X", end="")
        else:
            if j == 0 or j == i:
                print("X", end="")
            else:
                print("_", end="")
    print()'''

'''60.
 
    *
   ***
  *****
 *******
*********'''

'''r = int(input("Enter r: "))
for i in range(r):
    for s in range(r - i - 1):
        print(" ", end="")
    for j in range(2 * i + 1):
        print("*", end="")
    print()'''

'''61. 
    1
   123
  12345
 1234567
123456789'''
'''r = int(input("Enter r: "))
for i in range(r):
    for s in range(r - i - 1):
        print(" ", end="")
    for j in range(1,2 * i + 2):
        print(j, end="")
    print()'''

'''62.
    A
   ABC
  ABCDE
 ABCDEFG
ABCDEFGHI'''

'''r = int(input("Enter r: "))
for i in range(r):
    for s in range(r - i - 1):
        print(" ", end="")
    ch=65
    for j in range(2 * i + 1):
        print(chr(ch), end="")
        ch+=1
    print()'''

'''64.
    *
   *_*
  *___*
 *_____*
*********'''
'''r = int(input("Enter r: "))
for i in range(r):
    for s in range(r - i - 1):
        print(" ", end="")
    if i == 0:
        print("*", end="")
    elif i == r - 1:
        print("*" * (2 * r - 1), end="")
    else:
        print("*", end="")
        for j in range(2 * i - 1):
            print("_", end="")
        print("*", end="")
    print()'''

'''65.
     1
    11
   121
  1331
 14641'''
'''r = int(input("Enter r: "))
for i in range(r):
    for s in range(r - i - 1):
        print(" ", end="")
    n = 1
    for j in range(i + 1):
        print(n, end="")
        n = n * (i - j) // (j + 1)
    print()'''

'''66.
    1
   1*1
  1***1
 1*****1
111111111'''
'''r = int(input("Enter r: "))
for i in range(r):
    for s in range(r - i - 1):
        print(" ", end="")
    if i == r - 1:
        print("1" * (2 * r - 1), end="")
    else:
        print("1", end="")
        for j in range(2 * i - 1):
            print("*", end="")
        print("1", end="")
    print()'''

'''67.
    A
   B B
  C   C
 D     D
EEEEEEEEE'''

'''r = int(input("Enter r: "))
for i in range(r):
    for s in range(r - i - 1):
        print(" ", end="")
    if i == r - 1:
        print("1" * (2 * r - 1), end="")
    else:
        print(chr(65 + i), end="")
        for j in range(2 * i - 1):
            print(" ", end="")
        if i > 0:
            print(chr(65 + i), end="")
    print()'''

'''68.
    #
   *#* 
  **#** 
 ***#*** 
****#****'''
'''r= int(input("enter r: : "))
for i in range(1, r + 1):
    for j in range(i):
        print("*", end="")
    print("#", end="")
    for j in range(i):
        print("*", end="")
    print()'''

'''69.
*********
 ******* 
  ***** 
   ***
    *'''
 
'''r=int(input("enter r: : "))
for i in range(r):
    for j in range(i):
        print(" ", end="")
    for j in range(2 * (r - i) - 1):
        print("*", end="")
    print()'''

'''70.
* * * * * 
  * * * * 
    * * * 
      * * 
        *'''
'''r = int(input("Enter r: "))
for i in range(r, 0, -1):
    for j in range(r - i):
        print("  ", end="")
    for j in range(i):
        print("*", end=" ")
    print()'''

'''71.
123456789
 1234567
  12345
   123
    1'''
'''r = int(input("Enter r: "))
for i in range(r, 0, -1):
    for j in range(r - i):
        print(" ", end="")
    for j in range(1, 2 * i):
        print(j, end="")
    print()'''

'''72.
A B C D E
 A B C D
  A B C
   A B
    A'''
'''r = int(input("Enter r: "))
for i in range(r, 0, -1):
    print(" " * (r - i), end="")
    ch = 65  # ASCII for 'A'
    for j in range(i):
        print(chr(ch), end=" ")
        ch += 1        
    print()'''

'''73.
5 5 5 5 5
  4 4 4 4
    3 3 3
      2 2
        1'''

'''r = int(input("Enter r: "))
for i in range(r, 0, -1):
    print("  " * (r - i), end="") 
    for j in range(i):
        print(i, end=" ")   
    print()'''

'''74.
123456789
 1     7
  1   5
   1 3
    1'''
'''r = int(input("Enter r: "))
for i in range(r):
    print(" " * i, end="")
    for j in range(2 * r - 1):
        if i == 0:
            print(j + 1, end="")
        else:
            if j == 0:
                print("1", end="")
            elif j == 2 * r - 2 - i:
                print(2 * (r - i) - 1, end="")
            else:
                print(" ", end="")
    print()'''


'''75.
123456789
 1+++++7
  1+++5
   1+3
    1'''
'''r = int(input("Enter r: "))
for i in range(r):
    print("+" * i, end="")
    for j in range(2 * r - 1):
        if i == 0:
            print(j + 1, end="")
        else:
            if j == 0:
                print("1", end="")
            elif j == 2 * r - 2 - i:
                print(2 * (r - i) - 1, end="")
            else:
                print(" ", end="")
    print()'''

'''76.
x
xx
xxx
xxxx
xxx
xx
x'''
'''r = int(input("Enter r: "))

for i in range(1, r):
    print("x" * i)

for i in range(r, 0, -1):
    print("x" * i)'''

'''77.
1
12
123
1234
123
12
1'''
'''r = int(input("Enter r: "))
for i in range(1, r):
    for j in range(1, i + 1):
        print(j, end="")
    print()
for i in range(r, 0, -1):
    for j in range(1, i + 1):
        print(j, end="")
    print()'''

'''78.
   1
  12
 123
1234
 123
  12
   1'''
'''r = int(input("Enter r: "))
for i in range(1, r):
    print(" " * (r - i), end="")
    for j in range(1, i + 1):
        print(j, end="")
    print()
for i in range(r, 0, -1):
    print(" " * (r - i), end="")
    for j in range(1, i + 1):
        print(j, end="")
    print()'''

'''79.
1
1 2
1  3
1   4
1  3
1 2
1'''
'''r = int(input("Enter r: "))
for i in range(1, r):  # top half
    print("1", end="")
    for j in range(1, i):
        print(" ", end="")
    if i > 1:
        print(i)
    else:
        print()
print("1", end="")
for j in range(1, r - 1): # middle line
    print(" ", end="")
print(r)
for i in range(r - 1, 0, -1):# bottom half
    print("1", end="")
    for j in range(1, i):
        print(" ", end="")
    if i > 1:
        print(i)
    else:
        print()'''

'''80.
   *
  *_*
 *_*_*
*_*_*_*
 *_*_*
  *_*
   *  '''

'''r = int(input("Enter r: "))
for i in range(1, r):
    for j in range(r - i):
        print(" ", end="")   
    for j in range(i):
        print("*", end="")
        if j != i - 1:
            print("_", end="")    
    print()
for i in range(r, 0, -1):
    for j in range(r - i):
        print(" ", end="")
    for j in range(i):
        print("*", end="")
        if j != i - 1:
            print("_", end="")
    print()'''

'''81.
   *
  ***
 ***** 
******* 
 ***** 
  *** 
   *'''
'''r = int(input("Enter r: "))
for i in range(1, r):
    for j in range(r - i):
        print(" ", end="")
    for j in range(2 * i - 1):
        print("*", end="")
    print()
for i in range(r, 0, -1):
    for j in range(r - i):
        print(" ", end="")
    for j in range(2 * i - 1):
        print("*", end="")
    print()'''

'''82.
   *
  *_* 
 *___* 
*_____*
 *___* 
  *_*
   *'''
'''r = int(input("Enter r: "))

for i in range(1, r):
    for j in range(r - i):
        print(" ", end="")
    if i == 1:
        print("*")
    else:
        print("*", end="")
        for j in range(2 * i - 3):
            print("_", end="")
        print("*")

for i in range(r, 0, -1):
    for j in range(r - i):
        print(" ", end="")
    if i == 1:
        print("*")
    else:
        print("*", end="")
        for j in range(2 * i - 3):
            print("_", end="")
        print("*")'''

'''84.
    1
   212
  32123
 4321234
543212345'''
'''r = int(input("Enter r: "))

for i in range(1, r + 1):
    print(" " * (r - i), end="")
    for j in range(i, 0, -1):
        print(j, end="")
    for j in range(2, i + 1):
        print(j, end="")
    print()'''


'''85.
*         *
**       **
***     ***
****   ****
***** *****'''
'''r = int(input("Enter r: "))
for i in range(1, r + 1):
    for j in range(i):
        print("*", end="")
    for j in range(2 * (r - i) - 1):
        print(" ", end="")
    for j in range(i):
        print("*", end="")
    print()'''

'''86.
***** *****
****   ****
***     ***
**       **
*         *'''
'''r = int(input("Enter r: "))

for i in range(r, 0, -1):
    for j in range(i):
        print("*", end="")
    
    for j in range(2 * (r - i) - 1):
        print(" ", end="")
    
    for j in range(i):
        print("*", end="")
    
    print()'''


'''87.
***** *****
****   ****
***     ***
**       **
*         *
*         *
**       **
***     ***
****   ****
***** *****'''

'''r = int(input("Enter r: "))

for i in range(r, 0, -1):
    for j in range(i):
        print("*", end="")
    
    for j in range(2 * (r - i) - 1):
        print(" ", end="")
    
    for j in range(i):
        print("*", end="")
    
    print()

for i in range(2, r + 1):
    for j in range(i):
        print("*", end="")
    
    for j in range(2 * (r - i) - 1):
        print(" ", end="")
    
    for j in range(i):
        print("*", end="")
    
    print()'''

'''88.
    1
    2
    3
    4
123454321
    4
    3
    2
    1'''
'''r = int(input("Enter r: "))

for i in range(1, r):
    print(" " * (r - 1) + str(i))

for i in range(1, r + 1):
    print(i, end="")
for i in range(r - 1, 0, -1):
    print(i, end="")
print()

for i in range(r - 1, 0, -1):
    print(" " * (r - 1) + str(i))'''
















    