'''que1. find the length of string.
ex: programming o/p: 11'''

'''s=input("enter string: ")
print(len(s))'''

'''2.copy one string to another string.
input: s1=source output: s2=source'''

'''s1=input("enter string: ")
s2=s1
print(s2)'''

'''3.concatenate two strings.
example: s1=Hello, s2=world  output- HelloWorld'''

'''s1=input("enter string: ")
s2=input("enter string: ")
print(s1+s2)'''

'''4.compare two strings
s1=Test and s2=test output: not equal'''

'''s1=input("enter string: ")
s2=input("enter string: ")

if s1==s2:
    print("equal")
else:
    print("not equal")
    '''

'''5.comparing two string ignoring case.
s1=Test and s2=test output:  equal'''


'''s1=input("enter string: ")
s2=input("enter string: ")

if s1.lower()==s2.lower():
    print("equal")
else:
    print("not equal")'''
    
'''6.convert a string to upper case.
hello--->HELLO'''

'''s=input("enter str: ")
print(s.upper()) ''' 

'''s1 = input("")
s2 = input("")

same = True

if len(s1) != len(s2):
    same = False

else:
    for i in range(len(s1)):

        c1 = s1[i]
        c2 = s2[i]

        if c1 >= 'A' and c1 <= 'Z':
            c1 = chr(ord(c1) + 32)

        if c2 >= 'A' and c2 <= 'Z':
            c2 = chr(ord(c2) + 32)

        if c1 != c2:
            same = False
            break

if same:
    print("Same")
else:
    print("Different")'''  
    
'''7.convert a string into lower case>
HELLO-->hello'''

'''s=input("enter a str: ") 
print(s.lower())''' 

'''8.toggle the case off each character.
heLLo--->HEllO'''

'''s=input("enter str: ")
result=""
for ch in s:
    if ch>='A' and ch<='Z':
        result+=chr(ord(ch)+32)
    
    elif ch>='a' and ch<='z':
        result+=chr(ord(ch)-32)
        
    else:
        result+=ch
        
print(result)'''  

'''9.check whether a string is empty.
input: s1="" ,s2="A" output: s1=True,s2=Flase'''

'''s1 = input("Enter first string: ")
s2 = input("Enter second string: ")

print("s1 =", s1=="" )
print("s2 =", s2=="")'''

'''10.Trim leading ,trailing or extra  spaces.
s="hello world" ---->"hello world"'''

'''s = input("Enter string: ")
words = s.split()
result = ""

for i in range(len(words)):
    result += words[i]
    if i != len(words) - 1:
        result += " "

print(result)'''

'''11. get the character at the given index.
input: s=python,index =2 output:t'''

#s=input("enter str: ")
#print(s[2:3])

'''s=input("enter str: ")
index=int(input("enter index: "))
print(s[index])'''

'''12. get the unicode code point of a character at index.
s="A"index=0----->output= 65   '''

'''s = input("enter str: ")
index = int(input("enter index: "))

print(ord(s[index]))'''

'''13.get the unicode code point before index.
Hello,1----->72 for H'''

'''s = input("Enter string: ")
index = int(input("Enter index: "))

print(ord(s[index -1]))'''

'''s = input("Enter string: ")
index = int(input("Enter index: "))
ch = s[index - 1]
ascii_value = 0

for i in ch:
    ascii_value = ascii_value + ord(i)

print(ascii_value)'''


'''14.find the first occurrence of a character.
s=Banana,char=a------->1 index'''

'''s = input("Enter str: ")
ch = input("Enter character: ")

for i in range(len(s)):

    if s[i] == ch:
        print(i)
        break'''
        

'''14.find the last occurrence of a character.
s=Banana,char=a------->1 index'''

'''s = input("Enter string: ")
ch = input("Enter character: ")

for i in range(len(s)):

    if s[i] == ch:
        print(i)
        break'''
        
'''15.find the last ouccurrence of the character>
s=Banana,char=a------->5 index'''     

'''s = input("Enter string: ")
ch = input("Enter character: ")
last = -1
for i in range(len(s)):
    if s[i] == ch:
        last = i
print(last)'''

'''16.count total occurrence of the characyter.
programming,g----->2'''
'''s=input("enter str: ")
ch=input("enter character: ")
count=0
for i in s:
    if i==ch:
        count+=1
print(count)'''

'''17. Remove occurrences of a character.
banana,a----->bnn'''

'''s = input("Enter str: ")
ch = input("Enter character: ")
result = ""
for i in s:
    if i != ch:
        result += i

print(result)'''

'''18.replace occurrences of a character.
apple,p=x------------->axxle'''

'''s = input("Enter string: ")
old=input("enter char:  ")
new=input("enter new char: ")
result = ""

for i in s:
    if i ==old:
        result += new
    else:
        result +=i    

print(result)'''


'''19.find the highest frequence number.
abracadabra------->a'''

'''s=input("enter str: ")
max_char = ""
max_count = 0

for ch in s:
    count = 0
    for i in s:
        if i == ch:
            count += 1

    if count > max_count:
        max_count = count
        max_char = ch

print(max_char)'''

'''20. find the lowest frequency character.
aabbcde---->c,d,e'''

'''s=input("enter str: ")
min_count = len(s)
for ch in s:
    count = 0
    for i in s:
        if i == ch:
            count += 1
    if count < min_count:
        min_count = count

for ch in s:
    count = 0
    for i in s:
        if i == ch:
            count += 1
    if count == min_count:
        print(ch)'''
        
        
'''21.fine first non repeating character.
aabbcde---->c'''

'''s=input("enter str: ")
for ch in s:
    count = 0

    for i in s:
        if i == ch:
            count += 1

    if count == 1:
        print(ch)
        break'''
        
'''22.find the last reapting character. **
abracadabra---->r''' 
'''s = input("Enter str: ")
last=""
for i in range(len(s)-1,-1,-1):
    repeat=0
    for j in range(i):
        if s[i]==s[j]:
            repeat=1
    if repeat==1:
        print(s[i])
        break '''
        
'''23. Print all characters that occur exactly twice.
s=aabbcdee----->b,e'''
'''s=input("enter str: ")
for i in range(len(s)):
    count=0
    for j in range(len(s)):
        if s[i]==s[j]:
            count+=1
    if count==2 and s[i] not in s[:i] :
        print(s[i],end="  ")'''

'''24.Check if all characters in a string are unique (no repetition).
s1="abc",s2="abca"----------->s1=true,s2=false'''    

'''s=input("enter str: ")
unique=True
for i in range(len(s)):
    count=0
    for j in range(len(s)):
        if s[i]==s[j]:
            count+=1 
    if count > 1:
        unique=False
        break
print(unique)'''

'''25.Count total words in a string.
S = "This is a test"----->4'''

'''s=input("enter str: ").split()
count=0
for i in range(len(s)):
    count+= 1
print(count)'''

'''s=input("enter str: ")
count=1
for i in range(len(s)):
    if s[i]==" ":
        count+=1
print(count)'''

'''26.Find the first occurrence of a word.
s=test this test------------>10 index'''

'''s= input("enter str: ")
word=input("enter word: ")
 
for i in range(len(s)-len(word)+1):
    if s[i:i+len(word)] == word:
        print(i)
        break'''
        

#27.Find the last occurrence of a word. Test this test---->10 index
'''s=input("enter str: ")
word=input("enter word: ")
last=-1

for i in range(len(s)-len(word)+1):
    if s[i:i+len(word)] == word:
        last=i
print(last) '''   
    
    
#28.Count occurrences of a word.
'''s=input("str: ")
word=input("word: ")
count=0
for i in range(len(s)-len(word)+1):
    if s[i:i+len(word)]==word:
        count+=1
print(count)'''

#29.Remove occurrences of a word.
'''s=input("str: ")
word= input("word: ")
part=s.split(word)
new=""

for i in range(len(part)):
    new+=part[i]
print(new) '''

#30.Replace a word with another word.

'''s = input("str: ")
old = input("old word: ")
new_word = input("new word: ")

new = ""
i = 0
for k in range(len(s)):
    if i >= len(s):
        break
    if s[i:i+len(old)] == old:
        new += new_word
        i += len(old)
    else:
        new += s[i]
        i += 1
print(new)   '''

#31.Remove duplicate words.
'''s=input("str: ").split()
new=[]
for i in s:
    if i not in new:
        new += [i] 
for i in new:
    print(i,end=" ") '''
    
#32.Count frequency of each word.

'''s = input("enter str: ").split()
new = []
for i in s:
    if i not in new:
        count = 0
        for j in s:
            if i == j:
                count += 1
        print(i, ":", count)
        new += [i]'''
        
#33.Find the longest word.

'''s = input("enter str: ").split()
longest = s[0]
for i in s:
    if len(i) > len(longest):
        longest = i
print(longest)'''

#34.Find the shortest word.
'''s = input("enter str: ").split()
shortest = s[0]
for i in s:
    if len(i) < len(shortest):
        shortest = i
print(shortest)'''

#35.Find the first palindrome word.
'''s = input("enter str: ").split()
for i in s:
    if i == i[::-1]:
        print(i)
        break'''
        
#36.Reverse order of words. S = "one two three" "three two one"
'''s = input("enter str: ").split()

for i in range(len(s)-1, -1, -1):
    print(s[i], end=" ")'''
    
#37.Reverse each word. S = "cat dog" "tac god" 
'''s = input("enter str: ").split()
for i in s:
    print(i[::-1], end=" ")'''

'''s = input("enter str: ")
word = ""
for i in s + " ":
    if i != " ":
        word = i + word
    else:
        print(word, end=" ")
        word = ""'''
        

#38.Reverse words without split()

'''s = input("enter str: ")
word = ""
for i in range(len(s)-1, -1, -1):
    if s[i] != " ":
        word = s[i] + word
    else:
        print(word, end=" ")
        word = ""
print(word)'''

#39.Search all occurrences of a character. S = "banana", Char='a' 1, 3, 5 (indices) 
'''s = input("enter str: ")
ch = input("enter char: ")

for i in range(len(s)):

    if s[i] == ch:
        print(i, end=" ")'''
        
#40.Search all occurrences of a word. S = "a b a b", Word='b' 2, 6 (start indices)
'''s = input("enter string: ")
word = input("enter word: ")

for i in range(len(s) - len(word) + 1):

    if s[i:i+len(word)] == word:
        print(i, end=" ")'''
        
#41.Check if a string contains a substring (without using built-in method). S1 = "Hello", Sub="ell" TRUE
'''s=input("enter str: ")
sub=input("enter substring: ")
if sub in s:
    print("True")
    
else:
    print("False")'''
    
#42.Check if two strings are equal without equals(). S1 = "abc", S2 = "abc" TRUE
'''s1=input("enter str1: ")
s2=input("enter str2: ")

if s1==s2:
    print("TRUE")
else:
    print("FALSE")'''
    
#43.Check if two strings are rotations of each other. S1 = "abcde", S2 = "cdeab" TRUE
#s1=input("enter str1: ")
#s2=input("enter str2: ")

#44.Check if two strings are anagrams. S1 = "listen", S2 = "silent" TRUE
'''s1=input("enter s1: ")
s2=input("enter s2: ")
temp=0
if len(s1)==len(s2):
    for i in range(len(s1)):
        if s1[i] in s2:
            temp=1
        else:
            temp=0
            break
else:
    temp=0
if temp==1:
    print("Anagram")
else:
    print("Not Anagram")'''
    
#**45.Check whether a string starts/ends with another string. S = "apple pie", Prefix = "apple", Suffix = "pie" Start: True, End: True
'''s=input("enter str: ").split()
start=input("enter prefix: ")
end=input("enter suffix: ")

prefix_len=len(start)
suffix_len=len(end)

is_start = s[:prefix_len:] == start

is_end = s[-suffix_len:] == end if suffix_len > 0 else True

if is_start and is_end:
    print("Start: True, End: True")
else:
    print(f"Start: {is_start}, End: {is_end}")'''
    

#46.Check if a substring appears at both the start and end."abcabca", Sub="abca" TRUE
'''s=input("enter str: ")
sub=input("enter str: ")

if s[:len(sub)] == sub and s[-len(sub):] == sub:
    print("TRUE")
else:
    print("FALSE")'''
    
#47.Check for substring using concatenation trick. S1="CDAB", S2="ABCD" True (S1 is in S2+S2)
'''s1 = input("enter s1: ")
s2 = input("enter s2: ")
temp = s2 + s2
if s1 in temp:
    print("TRUE")
else:
    print("FALSE")'''
    
#48.Remove all vowels. S = "aeiou XYZ" " XYZ"
'''s=input("enter str: ")
new=""
for ch in s:
    if ch not in "aeiouAEIOU":
        new+=ch
        
print(new)'''


#49.Replace all consonants with '*' seema=*ee*a
'''s=input("enter str: ")
new=""
for ch in s:
    if (ch >= 'A' and ch <= 'Z') or (ch >= 'a' and ch <= 'z'):
        if ch not in "aeiouAEIOU":
            new += "*"
        else:
            new += ch
    else:
        new += ch
print(new)'''

#50.Remove all digits. S = "a1b2c3" "abc"
'''s=input("enter str: ")
new=""
digits="0123456789"
for ch in s:
    if ch not in digits:
        new+=ch
print(new)'''

#51.Extract only digits. S = "a1b2c3" "123"
'''s=input("enter str: ")
new=""
for ch in s:
    if ch >= '0' and ch <= '9':
        new += ch

print(new)'''

#52.Remove all special characters. S = "a!@b#c" "abc"
'''s=input("enter str: ")
new=""
special="!@#$%&*"
for ch in s:
    if ch not in special:
        new+=ch
print(new)'''

#53.Remove punctuation. S = "Hello, world!" "Hello world"
'''s=input("enter str: ")
new = ""

for ch in s:
    if (ch >= 'a' and ch <= 'z') or (ch >= 'A' and ch <= 'Z') or ch == ' ':
        new += ch
print(new)'''


#54.Replace duplicate chars with '$'. S = "hello" "he$lo
'''s=input("enter str: ")
new = ""
seen = ""
for ch in s:
    if ch in seen:
        new += "$"
    else:
        new += ch
        seen += ch
print(new)'''

'''55. Reverse only vowels.'''
#input: hello , output:holle

'''s = input("Enter string: ")
vowels="aeiouAEIOU"
result=""
rev=""

for i in s:
    if i in vowels:
        rev=i+rev

k=0
for i in s:
    if i not in vowels:
        result+=i
    else:
        result+=rev[k]
        k+=1

print(result)'''


'''56. Reverse only consonents.'''
#input: hello , output:lelho

'''s = input("Enter string: ")
vowels="aeiouAEIOU"
result=""
rev=""

for i in s:
    if i not in vowels:
        rev=i+rev

k=0
for i in s:
    if i  in vowels:
        result+=i
    else:
        result+=rev[k]
        k+=1

print(result)'''



'''57.Merge two strings alternatively.'''

'''s1 = input("Enter first string: ")
s2 = input("Enter second string: ")
result=""
k=0

for i in s1:
    result+=i
    result+=s2[k]
    k+=1

print(result)'''


'''58.Rotate characters left by 2 positions.'''

'''s = input("Input string: ")
result=""

for i in range(2,len(s)):
    result+=s[i]

result+=s[:2]
print("Result:",result)'''


'''59.Rotate characters right by 3 positions.'''
'''s = input("Input string: ")
result=""

result+=s[-3:]

for i in range(len(s)-3):
    result+=s[i]


print("Result:",result)'''



'''60.Append two strings but remove adjacent duplicates.'''
#miss+issue = missue

'''s1 = input("Enter string: ")
s2 = input("Enter second string: ")
result=s1
for i in range(len(s2)):
    if i == 0 and len(result) > 0:
        if result[-1] == s2[i]:
            continue
    result += s2[i]
print(result)'''


''' s1 = input("Enter string: ")
 s2 = input("Enter second string: ")
 result = s1
 for i in range(len(s2)):
     if len(result) > 0 and result[-1] == s2[i]:
         continue   
     result += s2[i]
 print(result)


 s1 = input("Enter string: ")
 s2 = input("Enter second string: ")
 result = s1'''


'''61.Count total alphabets, digits, and special characters.'''
 
'''s = input("Enter string: ")
alphabets=0
digits=0
special=0

for i in s:
    if i.isalpha()==True:
        alphabets+=1
    elif i.isdigit()==True:
        digits+=1
    elif i==" ":
        pass
    else:
        special+=1

print(f"Alphabets:{alphabets}, Digits:{digits}, Special Characters:{special}")'''


'''62. Count vowels and consonants.'''

'''s = input("Enter string (only alphabets allowed):")
vowels = "aeiouAEIOU"
v_count=0
c_count=0

for i in s:
    if i in vowels:
        v_count+=1
    else:
        c_count+=1

print("Vowels:{} ,Consonents:{}".format(v_count,c_count))'''


'''63.Count frequency of each character.'''

'''s = input("Enter string: ")
result=""

for i in s:
    if i not in result:
        count=0
        for j in s:
            if i==j:
                count+=1
        
        print(f"{i}:{count}",end=", ")
        result+=i'''

'''64.Count frequency of each vowel.'''

'''s = input("Enter string:")
 vowels="aeiouAEIOU"
 result=""

 for i in s:
     if i not in result:
         count=0
         if i in vowels:
             count+=1
         print(f"{i}:{count}"," ")
         result+=i'''

'''s = input("Enter string: ")
vowels = "aeiouAEIOU"
result = ""

for i in s:
    if i not in result:
        if i in vowels:
            count = 0
            for j in s:
                if i == j:
                    count += 1
            print(f"{i}:{count}", end=" ")
        result += i '''

'''65.Count palindromic substrings.'''
# S = "aaa"  -> 6 (a, a, a, aa, aa, aaa)

#Remaining one :)
'''s = input("Enter string: ")
count=0


for i in range(len(s)):
    for j in range(i,len(s)):
        sub = s[i:j+1]
        if sub==sub[::-1]:
            count+=1

print(f"Count: {count}")'''


'''66.Count number of sentences in a paragraph.'''

'''s = input("Enter Paragraph: ")
count=0

for i in range(len(s)):
    if s[i-1].isalpha()==True and s[i]==".":
        count+=1

print("Count:",count)'''


'''67.Count how many times a substring appears.'''

'''s = input("Enter string: ")
ss = input("Enter substring: ")
count=0

for i in range(len(s)-len(ss)+1):
    for j in range(len(ss)):
        if ss[j]!=s[i+j]:
            pass
        else:
            count+=1

print("Count of SubString:",int(count/len(ss)))'''



'''68.Count the sum of digits present in a string.'''

'''s = input("Enter string: ")
sum=0

for i in s:
    if i.isdigit()==True:
        sum+=int(i)

print("Sum:",sum)'''



'''69.Count how many times 'life' appears in a string.'''

'''s = input("Enter string: ")
ss = "life"
count=0

for i in range(len(s)-len(ss)+1):
    for j in range(len(ss)):
        if ss[j]!=s[i+j]:
            pass
        else:
            count+=1

print("Count of","life:",int(count/len(ss)))'''



'''70. Compare the number of times 'the' and 'is' appear.'''

'''s = input("Enter string: ")
l = s.split()
is_count=0
the_count=0

for i in l:
    if i=="is":
        is_count+=1
    elif i=="the":
        the_count+=1

print(f"the:{the_count} ,is:{is_count}")'''



'''71.Print all substrings.'''

'''s = input("Enter string: ")
result=""

for i in range(len(s)):
    for j in range(i,len(s)):
        sub = s[i:j+1]
        result+=sub+","

print(f"Count: {result}")'''



'''72.Print all substrings of length n.'''
#Input:S = "abc", n = 2    ,Output:"ab, bc"

'''s = input("Enter string: ")
result=""

for i in range(len(s)):
    for j in range(i,len(s)):
        sub = s[i:j+1]
        if len(sub)==2:
            result+=sub+","

print(f"Count: {result}")'''



'''73.Find the longest palindromic substring.'''
#babad -> bab
'''s = input("Enter string: ")
result=""
max=0

for i in range(len(s)):
    for j in range(i,len(s)):
        sub = s[i:j+1]
        if len(sub)>=max and sub==sub[::-1]:
            max=len(sub)
            result=sub

print(f"Count: {result}")'''



'''74 .Find the longest substring without repeating characters..'''
#S = "abcabcbb" -> abc
'''s = input("Enter string: ")
result=""

max=0

for i in range(len(s)):
    for j in range(i,len(s)):
        sub = s[i:j+1]

        unique=True
        for k in sub:
            count=0
            for l in sub:
                if k==l:
                    count+=1
            if count>1:
                unique=False
                break

        if unique and len(sub)>max:
            max=len(sub)
            result=sub            

print(f"Longest substring with non-rep character: {result} ")'''



'''75.Find the longest common prefix among strings.'''
#Strings = ["flower", "flow", "flight"]   ->    output: fl

'''s = input("Enter string: ")
l = s.split()
result=""

for i in range(len(l)):
    for j in range(len(l[i])):
        if  l[i][j] == l[i+1][j] == l[i+2][j]:
            result+=l[i][j]
        else:
            break

print(result)'''



'''80.Print list items containing all characters of a given word.'''

'''s1 = input("Enter string: ")
ch = input("Enter characters: ")

l1 = s1.split()
result=""

for i in l1:
    for j in i:
        if j in ch and j not in result:
            result+=j

print(result)'''


'''81.Generate a hash code or UUID.'''
#test -> 3556498


'''s = input("Enter string:")
hash=0

for i in s:
    hash=(hash*31)+ord(i)
print(hash)'''


'''82.Create a string from a character array.'''
'''ch=['t','e','s','t']
result=""
for i in range(len(ch)):
    result+="".join(ch[i])
print(result)'''


'''83.Create a string from a byte array.'''
'''ch=[72,101,108]
result=""

for i in range(len(ch)):
    result+=chr(ch[i])
print(result)'''



'''84.Print ASCII value of each character.'''

'''n = input("Enter characters (separate by ,): ")
l = n.split(",")
result=""

for i in l:
    result+=str(ord(i))+","
print(result)'''



'''85.Convert string into a char array without built-in functions.'''

'''s = input("Enter string: ")
ch=list()
for i in s:
    ch.append(i)

print(ch)'''


'''86.Print all permutations of a string without repetition.'''
#xy -> xy,yx

'''s = input("Enter string: ")
used=[]
result=""

for i in s:
    for j in s:
        if i!=j:
            result+=i+j+" "

    if result not in used:
        used.append(result)
print(result)'''


'''87. Print all permutations of a string with repetition.'''

'''s = input("Enter string: ")
used = []

for i in range(len(s)):
    for j in range(len(s)):
        for k in range(len(s)):

            if i != j and j != k and i != k:

                perm = s[i] + s[j] + s[k]

                if perm not in used:
                    used.append(perm)
                    print(perm)'''



'''88. Rearrange a string so that identical characters are at least d distance apart.'''
#aaabc  ,2 ->  abaca

#incomplete , added to remain
'''s = input("Enter string: ")
d = int(input("Enter distance: "))
result=""

for i in range(len(s)//d):
    result+=s[::d+1]
    s = s[len(s)//d:]
    print(s)

print(result)'''



'''89. Remove 'b' and 'ac' from a string.'''

'''s = input("Enter string: ")
result=" "

# for i in range(len(s)):
#     for j in range(i,len(s)):
#         result +=s[i:j+1] +" "


for i in range(len(s)):
    if i==0:
        if s[i]!="b" and s[i]+s[i+1]!="ac":
            result+=s[i]
    elif i==len(s)-1:
        if s[i]!="b" and s[i-1]+s[i]!="ac":
            result+=s[i]
    else:
        if s[i]!="b" and s[i]+s[i+1]!="ac":
            result+=s[i]

print(result)


# i = 0
# while i < len(s):

#     if s[i] == 'b':
#         i += 1

#     elif i < len(s)-1 and s[i] + s[i+1] == "ac":
#         i += 2

#     else:
#         result += s[i]
#         i += 1

# print(result)'''


'''90.Remove adjacent duplicates recursively.'''
#abzxxzy -> aby

'''s = input("Enter string: ")
stack = ""

# for i in s:
#     if len(stack) > 0 and stack[-1] == i:
#         stack = stack[:-1]   # remove duplicate
#     else:
#         stack += i           # add character

# print(stack)


for i in s:
    if len(stack)>0 and stack[-1] == i:
        stack=stack[:-1] 
    else:
        stack+=i'''


'''91 Check if two strings are interleaving of another string.
#S1 = "aab", S2 = "axy",    ->    S3 = "aaxaby"'''

'''s1 = input("Enter string1: ")
s2 = input("Enter string2: ")
S = input("Enter main String: ")
flag=True
visited=""
s = s1+s2
if len(s)!=len(S):
    flag=False
else:
    s=sorted(s)
    S=sorted(S)
    for i in s:
        if s.count(i)!=S.count(i):
            flag=False

print(flag)'''



'''92.Check if two strings are pq-balanced. 

input:
S1 = "pqqp", S2 = "qpqp" 
Example dependent on specific "pq-balanced" definition'''

'''s1=input("Enter string 1: ")
s2=input("Enter string 2: ")
countp1=0
countq1=0
for i in s1:
    if i=="p":
        countp1+=1
    elif i=="q":
        countq1+=1

countp2=0
countq2=0
for i in s2:
    if i=="p":
        countp2+=1
    elif i=="q":
        countq2+=1
      
if countp1==countp2 and countq1==countq2:
    print("\nstrings are pq balanced")    
else:
    print("\nstrings are not pq balanced")'''



'''97.Check if two given strings appear at the end of each other (ignoring case). 

input:
S1 = "abc", S2 = "Xabc" output:TRUE'''


'''s1=input("Enter s1: ").lower()
s2=input("Enter s2: ").lower()
found=1

if len(s1)>len(s2):
    for i in range(-1,-len(s2)-1,-1):
        if s1[i]!=s2[i]:
            found=0
            break
else: 
    for i in range(-1,-len(s1)-1,-1):
        if s1[i]!=s2[i]:
            found=0
            break
        
if found==1:
    print("True")
else:
    print("False")'''


'''98.Check if the first 'z' is immediately followed by another 'z'. 
1.
input:
    S = "zzyy"
output1"
    True
2.
input: 
    S1 = "zyzz"
output: 
    False'''


'''s1=input("Enter s1: ")

found=0
for i in range(len(s1)): 
    if s1[i]=="z":
        if s1[i+1]=="z":
            found=1
            break
        else:
            break
if found==1:
    print("True")
else:
    print("False")'''


'''99.Check if a 'z' is happy (surrounded by same chars). 

input:
S = "azzb" 

output:
FALSE'''

'''s=input("Enter s:")
found=1
for i in range(len(s)):
    if i!=0 and i!=len(s)-1:
        if s[i]=="z":
            if s[i-1]!=s[i+1]:
                found=0
                break
                
if found==1:
    print("TRUE")
else:
    print("FALSE")'''


'''100.Return true if string contains 'abc' not followed by '.'

1.
input:
 S = "abcx"
output: 
 S: True

2.
input:
 S = "abc."
output: 
 S: False'''

'''s=input("Enter s: ")

if "abc" in s:
    if "abc." not in s:
        print("True")
    else:
        print("False")'''

'''101.Check if a string is a valid palindrome ignoring spaces and punctuation. 

input:
S = "A man, a plan, a canal: Panama"

output:
TRUE'''


'''s=input("Enter string: ").lower()
res=""
for i in s:
    if i.isalnum():
        res=res+i
        
print(res)        

rev=""
for i in res:
    rev=i+rev
    
if rev==res:
    print("TRUE")
else:
    print("FALSE") '''   
    
    






















           





















































































