n=int(input("e the num"))
sum=1
while(n>0):
    d=n%10
    sum*=d
    n=n//10
print(sum)
