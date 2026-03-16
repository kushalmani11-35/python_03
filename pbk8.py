n=int(input("e the num"))
n2=n
sum=0
while(n>0):
    d=n%10
    sum=sum*10+d
    n=n//10
if(sum==n2):
    print("it is a palindrome")
else:
    print("its is not a palindrome")    
