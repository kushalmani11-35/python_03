m=int(input("enter the num"))
n=int(input("enter the num"))
sum=0
while(m<=n):
    count=0
    i=1
    while(i<=m):
        if(m%i==0):
            count+=1
        i+=1    
    if(count==2):
        sum+=m
    m+=1
print(sum) 