'''1)	WAP to find out the sum of all integer between 100 and 200 which are divisible by 9'''

'''a=int(input("Enter starting num: "))
b=int(input("Enter ending num: "))
sum=0

for n in range(a,b+1): 
    if n%9==0:
        sum=sum+n
print("Sum:",sum)'''


'''2)WAP to print Square, Cube and Square Root of all numbers from 1 to N'''

'''n = int(input("Enter Number: "))

for i in range(1,n+1):
    sq=i**2
    cube=i**3
    sq_root=i**0.5
print("Square:",sq)
print("Cube:",cube)
print("Square Root:",sq_root)'''


'''3) WAP to find out all the leap years between two entered years'''
'''x = int(input("Enter first year: "))
y = int(input("Enter second year: "))

print("Leap years are:")
for year in range(x,y):
    if (year%400==0) or (year%4==0) and (year%100!=0):
        print(year)'''

'''4)
1
00
111
0000
11111'''

'''n=int(input("Enter num: "))
i = 1
while i <= n:
    j=1
    while j<=i:
        if i%2==0:
            print("0"*i) 
            break
        else:
            print("1"*i)
            break
        j+=1
    i+=1'''

'''5)
A
AB
ABC
ABCD
ABCDE'''

'''n = int(input("Enter Number: "))
i=1
while i <= n:
    print()
    j = 1
    ch=65
    while j <= i:
        print(chr(ch),end ="")
        j+=1
        ch+=1
    i+=1'''


'''6)
a
ab
abc
abcd
abcde'''

'''n = int(input("Enter Number: "))
i=1
while i <= n:
    print()
    j = 1
    ch=97
    while j <= i:
        print(chr(ch),end ="")
        j+=1
        ch+=1
    i+=1'''

'''7.
enter n6
     *
    **
   ***
  ****
 *****
******'''

'''n = int(input("Enter number: "))
i = 1 
while i <= n:
    print()
    space = 1
    while space<=(n-i):
        print(" ",end="")
        space+=1
    j = 1
    while j <= i :
        print("*",end="")
        j+=1
    i+=1'''

'''8)enter n6
654321
 65432
  6543
   654
    65
     '''

'''n = int(input("Enter Number: "))
i = 1
while i < n:# 6 to 6 ,i<=n
    space = 1
    while space < i:
        print(" ",end="")
        space += 1
    j = n
    while j >= i:
        print(j,end="")
        j=j-1
    print()
    i= i+1'''
   
'''9)
     1
    10
   101
  1010
 10101
101010'''


'''n = int(input("Enter Number"))
i = 1
while i <= n:
    
    space = 1
    while space <= n - i:
        print(" ", end="")
        space += 1

    j = 1
    while j <= i:
        print((j - 1) % 2, end="")
        j += 1

    print()
    i += 1 '''

'''10)
enter n 6
0
0 1 
0 1 2 
0 1 2 3 
0 1 2 3 4 '''

n = int(input("Enter Number: "))

i = 0
while i < n:

    j = 0
    while j <= i:
        print(j, end=" ")
        j += 1

    print()
    i += 1






















 























        
        

































