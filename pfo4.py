# wap to print n natural number
'''n=int(input("enter number"))
for i in range(1,n+1,1):
         print(i)'''

#  wap to print even number
''' n=int(input("enter number")) 
for i in range(0,n+1,2):
          print(i)'''

# wap to print odd number
'''n=int(input("enter number"))
for i in range(1,n+1,2):
         print(i)     '''    

# wap to print reverse of a nnumber        
'''n=int(input("enter number"))
string=str(n)
rev=''
leng=len(string)-1

for i in range(leng,-1,-1):
        digit = string[i]
        rev = rev + digit

reversed_number = int(rev)
print(f"The reverse of {n} is: {reversed_number}")'''


# Print numbers from 1 to 10 using a for loop.
 
'''for i in range(1,10+1,1):
 print(i)'''

# Print all even numbers from 1 to 20.
'''for i in range(2,21,2):
         print(i)'''

'''for i in range(1,21):
         if i%2==0:
          print(i)'''

# wap to calculate the sum of first 10 natural number

'''sum=0
for i in range(1,11):
          sum+=i
print(sum)'''

# 4. Print Each Character in a String
'''
for i in 'python':
         print(i)'''

# 5. Print a Multiplication Table (e.g., for 5)
'''n=int(input("enter anumber:  "))
for i in range(1,11):
         
         print(f"{n} x {i} = {n * i}")'''

#  Calculate the Factorial of a Number

'''n = int(input("Enter a number: "))
fact = 1
for i in range(1, n + 1):
    fact *= i 
print(f" {n} is {fact}")'''

# Display All Multiples of 3 Between 1 and 100
'''n=int(input("enter a number:  "))
for i in range(1,n-1,1):
         if i%3==0:
           print(i)'''

# 7. Count the Number of Vowels in a String

'''n=input("enter a string")
for i in n:
        if i in 'aeiou' :
         print(i)'''

# Count the number of digits in a given number (e.g., 12345 has 5 digits).
'''a=int(input("enter"))
count=0
for i in str(a):
         count+=1
print(count)'''


# wap tp remove duplicate from the list    
'''a=[1,2,1,3,4]
out=[]
for i in a:
         if a[i]not in out:
                 out+=[a[i]]
print(out)'''


   
# wap to print all the integet present in alist
'''n=['ram',1,2,'khushi']
for i in n:
         
         if type(i)==int:
            print(i)'''

# wap to find the length of coll
'''n=[1,2,3,3.3,'ram']
count=0
for i in n:
    count+=1 
print(count)'''


# wap to print all even no in a list
'''n=[10,3.2,40,'rama'] 
for i in n:
    if type(i)==int:
        if i%2==0 :
            print(i) '''

# wap to print even index from the list
'''n=[10,3.2,40,6]
for i in range(0,len(n),2):
    print(n[i])'''

# wap to revesere a string
'''n = input("Enter a string: ")
rev = ''
for i in range(len(n) - 1, -1, -1):
    rev += n[i]

print(rev)'''

# wap to print only lowercase character if it is in even ascii value
'''n=input("enter a string")
for i in n:
    if 'a'<=i<='z':
       if ord(i)%2==0:
           print(i)'''


# wap to output[300,200,350,360,390]
'''n=[100,200,50,40,10]
sum=0
out=[]
for i in n:
    sum+=i
for i in n:
    b=sum-i
    out.append(b)
print(out)'''


# or

'''n=[100,200,50,40,10]
out=[]
for i in n:
    out.append(sum(n)-1)
print(out) '''  

# wap to count no of vowel in a string
'''a=input("enter a string")
count=0
for i in a:
    if i in 'aeiou':
        count+=1
print(count)'''

# Print each element of the list: [5, 10, 15, 20, 25].
'''a=[5, 10, 15, 20, 25]
count=0
for i in a:
         count+=1
print(count)'''

# Print the square of numbers from 1 to 5.
'''square=1
for i in range(1,6,1):
         square=i*i
         print(square)'''

# Calculate the sum of numbers from 1 to 100 using a for loop
'''sum=0
for i in range(1,101,1):
         sum+=i
print(sum)'''


# wap tp print keys from dict
'''d={1:10,2:30,3:78}
for i in d:
    print(i)'''
# wap tp print values from dict
'''d={1:10,2:30,3:78}
for i in d.values():
    print(i)'''

# wap tp print keys values pair from dict
"""d={1:10,2:30,3:78}
for i in d.items():
    print(i)"""

# wap tp print item from dict if keys are string and values are integer
'''d={1:10,'b':30,3:78,'c':56}
for key,values in d.items():
    if type(key)==str and type(values)==int:
        print(key,values)'''


# wap to print key values if both are same
'''d={10:10,'b':30,3:78,'c':56}
for i ,j in d.items():
         if i==j:
                 print(i,j)'''
#  wap to print {'power':5,'star':4}
'''a='khushi gupta' 
d={}
for i in a.split():
    
                d[i]=len(i)
        
print(d) '''
#   wap to print {'power':'rewop', 'star':'rats'}
'''a = 'power star'.split()
d = {}

for i in a:
    d[i] = i[::-1]

print(d)'''
# Print numbers from 10 to 1 (in reverse order)
'''for i in range(10,-0,-1):
        print(i)''' 

# Count how many times a specific element appears in a list red
'''a=["red", "blue", "red", "green", "red"]
count=0
for i in a:
         if i=="red":
                 count+=1
print(count)'''


# Multiply all elements in a list by 2 and print them
'''a=[1, 2, 3,4]

for i in a:
         
  print(i*2)'''

# . Print the square of numbers from 1 to 5 using range()
'''for i  in range(1,6,1):
         print(i*2)'''


# Use range() to sum all numbers from 1 to 100

'''sum=0
for i in range(1,101,1):
         sum+=i
print(sum)'''

#Loop through this list and print each element with its index:(enumerate)
"""colors = ["red", "green", "blue"]
for index,values in enumerate(colors):
         print(index,values)"""


# . Print only the even-indexed items in the list:
'''numbers = [10, 20, 30, 40, 50]
for index,values in enumerate(numbers,0):
         if index%2==0:
                 
          print(index,values)'''


# Print a menu using enumerate() starting from 1:
'''numbers = [10, 20, 30, 40, 50]
for index,values in enumerate(numbers,1):
         print(index,values)'''


# print prime no from 1 to 50
'''for num in range(2, 51):  
    count = 0
    for i in range(1, num + 1):
        if num % i == 0:
            count += 1
    if count == 2:
        print(num)'''

# Write a program that takes a positive integer from the user and prints the frequency of each digit (0–9) in the number using a for loop.

'''number = input("Enter a number: ")
for digit in '0123456789':
    count = 0
    for ch in number:
        if ch == digit:
            count += 1
    if count > 0:
        print(f"Digit {digit}: {count} time(s)")'''


# wap to extract non defalut from list
'''a=[10,0,3,(),[],False]
s=[]
for i in a:
    if i not in['',0,0.0,0.0j,{},set(),(),[]]:
        print(i)'''


# wap to check wheather the list is homogeneous or not
'''a=[10,20,30.0,40]
var=True
var1=type(a[0])
for i in a:
    if type(i)!=type(var1):
        var=False
if var:
    print('homo')  
else:
    print("non")   ''' 
  
# wap to fill space with *
'''a='khus  h i'
out=''
for i in a:
        if i ==' ':
          out+='*'
        else:
             out+=i  
print(out)'''

# wap to count the no of occurance of specified character
'''a='i am khuhsi'
b=input("enter a character")
count=0
for b in a:
       if a[0]==b:
        count+=1
print(count)'''


# wap tp reverse a word as well as string
'''a='today is worst day'
s=''
for i in range(len(a)-1,-1,-1):
         s+=a[i]
print(s)''' 

# or
'''a='today is worst day'
s=''
for i in a:
        s=i+s
print(s)'''

# reverse the words
'''a='today is worst day'.split()
s=''
for i in a:
         s+=i[::-1]+' '
print(s)'''

# wap to cgeck even or add if even print same otherwise print middle one
'''a='hi how are you'.split()
s={}
for i in a:
          if len(i)%2==0:
                s[i]=i
          else:
                  
                  mid=len(i)//2
                  s[i]=i[mid]
print(s)
               '''   
#  wap to print letters                 
'''a='push maadi kushi padi'.split()
s={}
for i in a:
          if len(i)%4==0:
                s[i]=i[0]+i[-1]
          else:
                  
                  if len(i)%5==0:
                     mid=len(i)//2
                     s[i]=i[mid]
print(s)'''

# wap to print vowel from string    
'''a='rama krishna hari'.split()
d={}

for i in a:
      if ['a','e','i','o','u'] in a :
        d[i]=i
print(d) ''' 

# wap to to print output
'''a=['jio.com','python.py','file1.txt','google.com']
s=[]
for i in a:
  b=i.split('.')
  if b[-1] not in s:
     s.append(b[-1])

           
print(s)'''
# output=['com', 'py', 'txt']

# wap to print 
'''a=['jio.com','python.py','file1.txt','google.com']

d={}
for i in a:
  t=i.split('.')
  if t[-1] in d:
   d[t[-1]].append(t[0])
  else:
    d[t[-1]]=[]
    d[t[-1]].append(t[0])
print(d)'''

#  output:{'com': ['jio', 'google'], 'py': ['python'], 'txt': ['file1']}


# wap to use enumerate    
'''s='hello'
d={}
for index,value in enumerate(s,0):
        
               d[index]=value
print(d)'''

# wap to print value of string if it is palidrome
'''l=[10,'dad',10,'mom','dad',10]
for i in range(len(l)):
    if i == len(l)-1:
       if l[0]==l[i]:
         print('same')
       else:
        print("not")'''

         
         
        #  NESTED FOR LOOP


# for i in range(14,16):                     
#     for j in range(i+1,i+4) :
#         print(i,j) 


# output
# 14 15        
# 14 16
# 14 17
# 15 16
# 15 17
# 15 18
         
# for i in range(2,5):
#          for j in range(i*2,(i*3)+1,i):
#                  print(i,j)

# output
'''2 4
2 6
3 6
3 9
4 8
4 12'''
                  
            
'''a=['rama','krishna','sita']
d={}
for i in a:
    b=''

    for j in i:
        if j in 'aeiou':
            b+=j
            
            d[i]=b
            
print(d)'''
# output     
# {'rama': 'aa', 'krishna': 'ia', 'sita': 'ia'}        
# a=[10,'Kushi','mansi',30,40]     
# d={}   
# for i  in a:
#     c=''
#     if type(i)==str:
#         for j in i:
#               if 'A' <= j<= 'Z':
#                 c+= chr(ord(j) + 32)  
#               elif 'a' <= j <= 'z':
#                 c += chr(ord(j)- 32)  
#         d[i]=c
# print(d)



# for i in range(1,11):
#          for j in range(i,i+1):
#                  print(i,j)                                      



# for i in range(65,67):
#          for j in range(i+1,i+3):        
#                  print(chr(i),chr(j))



         


# a="khushi"
# count=0
# for i in a:
#     if i in 'aieou':
#         count+=1  
# print(count)   
    
'''a=int(input("enter"))
count=0
for i in str(a):
         count+=1
print(count)'''